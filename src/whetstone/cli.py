from __future__ import annotations

import argparse
import ast
import io
import os
import random
import shlex
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import tokenize
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path


CHANGES = {
    "==": "!=",
    "!=": "==",
    "<": ">=",
    "<=": ">",
    ">": "<=",
    ">=": "<",
    "True": "False",
    "False": "True",
}
SKIP_DIRS = {
    ".git",
    ".mypy_cache",
    ".pytest_cache",
    ".venv",
    "__pycache__",
    "build",
    "dist",
    "ideas",
    "node_modules",
    "venv",
}


@dataclass(frozen=True)
class Mutation:
    line: int
    column: int
    before: str
    after: str
    kind: str


@dataclass(frozen=True)
class Drill:
    filename: str
    source: str
    changed_source: str
    mutation: Mutation
    project_root: Path
    relative_path: Path


def _character_column(line: str, byte_column: int) -> int:
    return len(line.encode("utf-8")[:byte_column].decode("utf-8", errors="ignore"))


def find_candidates(source: str) -> list[Mutation]:
    """find comparison changes and boolean values used in conditions."""
    if not source:
        return []

    try:
        tree = ast.parse(source)
        tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
    except (SyntaxError, tokenize.TokenError, IndentationError):
        return []

    lines = source.splitlines()
    found: list[Mutation] = []
    operator_names = {
        ast.Eq: "==",
        ast.NotEq: "!=",
        ast.Lt: "<",
        ast.LtE: "<=",
        ast.Gt: ">",
        ast.GtE: ">=",
    }
    condition_nodes: list[ast.AST] = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.If, ast.While, ast.IfExp, ast.Assert)):
            condition_nodes.append(node.test)
        elif isinstance(node, ast.comprehension):
            condition_nodes.extend(node.ifs)
        elif isinstance(node, ast.match_case) and node.guard is not None:
            condition_nodes.append(node.guard)
    condition_ids = {
        id(child)
        for condition in condition_nodes
        for child in ast.walk(condition)
    }

    def position(line_number: int, byte_column: int) -> tuple[int, int]:
        return line_number, _character_column(lines[line_number - 1], byte_column)

    for node in ast.walk(tree):
        if (
            not isinstance(node, ast.Compare)
            or id(node) not in condition_ids
            or len(node.ops) != 1
        ):
            continue
        operator = operator_names.get(type(node.ops[0]))
        replacement = CHANGES.get(operator or "")
        if replacement is None:
            continue
        start = position(node.left.end_lineno, node.left.end_col_offset)
        end = position(node.comparators[0].lineno, node.comparators[0].col_offset)
        for token in tokens:
            if token.type == tokenize.OP and token.string == operator:
                if start <= token.start < end:
                    kind = "equality" if operator in {"==", "!="} else "ordering"
                    found.append(
                        Mutation(
                            token.start[0],
                            token.start[1],
                            operator,
                            replacement,
                            kind,
                        )
                    )
                    break

    for condition in condition_nodes:
        for node in ast.walk(condition):
            if not isinstance(node, ast.Constant) or type(node.value) is not bool:
                continue
            line_number = node.lineno
            column = _character_column(lines[line_number - 1], node.col_offset)
            before = "True" if node.value else "False"
            replacement = CHANGES[before]
            if any(
                token.type == tokenize.NAME
                and token.start == (line_number, column)
                for token in tokens
            ):
                found.append(Mutation(line_number, column, before, replacement, "boolean"))

    unique = {(item.line, item.column): item for item in found}
    return list(unique.values())


def make_drill(
    filename: str,
    source: str,
    mutation: Mutation,
    project_root: Path,
    relative_path: Path,
) -> Drill:
    lines = source.splitlines(keepends=True)
    line = lines[mutation.line - 1]
    lines[mutation.line - 1] = (
        line[: mutation.column]
        + mutation.after
        + line[mutation.column + len(mutation.before) :]
    )
    return Drill(filename, source, "".join(lines), mutation, project_root, relative_path)


def history_path() -> Path:
    data_home = os.environ.get("XDG_DATA_HOME")
    root = Path(data_home) if data_home else Path.home() / ".local" / "share"
    return root / "whetstone" / "history.sqlite3"


def ensure_history_schema(db: sqlite3.Connection) -> None:
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS attempts (
            id INTEGER PRIMARY KEY,
            played_at TEXT NOT NULL,
            filename TEXT NOT NULL,
            seconds REAL NOT NULL,
            caught INTEGER NOT NULL,
            fixed INTEGER,
            kind TEXT NOT NULL DEFAULT 'unknown'
        )
        """
    )
    columns = {row[1] for row in db.execute("PRAGMA table_info(attempts)")}
    if "fixed" not in columns:
        db.execute("ALTER TABLE attempts ADD COLUMN fixed INTEGER")
    if "kind" not in columns:
        db.execute("ALTER TABLE attempts ADD COLUMN kind TEXT NOT NULL DEFAULT 'unknown'")


def save_result(
    filename: str,
    elapsed: float,
    caught: bool,
    fixed: bool | None,
    kind: str,
) -> None:
    path = history_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as db:
        ensure_history_schema(db)
        db.execute(
            "INSERT INTO attempts (played_at, filename, seconds, caught, fixed, kind) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (
                datetime.now(timezone.utc).isoformat(timespec="seconds"),
                filename,
                elapsed,
                int(caught),
                None if fixed is None else int(fixed),
                kind,
            ),
        )


def show_history() -> int:
    path = history_path()
    if not path.exists():
        print("No rounds saved yet.")
        return 0

    try:
        with sqlite3.connect(path) as db:
            ensure_history_schema(db)
            rows = db.execute(
                "SELECT played_at, filename, seconds, caught, fixed "
                "FROM attempts ORDER BY id DESC LIMIT 12"
            ).fetchall()
            total, caught = db.execute(
                "SELECT COUNT(*), COALESCE(SUM(caught), 0) FROM attempts"
            ).fetchone()
            kinds = db.execute(
                "SELECT kind, COUNT(*), COALESCE(SUM(caught), 0) "
                "FROM attempts GROUP BY kind ORDER BY kind"
            ).fetchall()
    except sqlite3.Error as error:
        print(f"Couldn't read your history: {error}", file=sys.stderr)
        return 2

    if not rows:
        print("No rounds saved yet.")
        return 0

    print(f"{caught} of {total} caught")
    if kinds:
        print("By change type:")
        for kind, attempts, kind_caught in kinds:
            print(f"  {kind}: {kind_caught} caught, {attempts - kind_caught} missed")
    print()
    for played_at, filename, seconds, was_caught, fixed in rows:
        stamp = played_at.replace("T", " ").replace("+00:00", " UTC")
        result = "caught" if was_caught else "missed"
        fix = "" if fixed is None else ("  fixed" if fixed else "  fix missed")
        print(f"{stamp}  {result:6}  {seconds:5.1f}s  {filename}{fix}")
    return 0


def color_enabled() -> bool:
    return sys.stdout.isatty() and "NO_COLOR" not in os.environ


def color(text: str, code: str) -> str:
    if not color_enabled():
        return text
    return f"\033[{code}m{text}\033[0m"


def read_python_file(path: Path) -> str | None:
    if path.suffix.lower() != ".py":
        return None
    try:
        source = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return None
    return source


def files_in(folder: Path) -> list[Path]:
    files = []
    for root, directories, names in os.walk(folder):
        directories[:] = sorted(name for name in directories if name not in SKIP_DIRS)
        for name in names:
            file_path = Path(root) / name
            if file_path.suffix.lower() == ".py" and not file_path.is_symlink():
                files.append(file_path)
    return sorted(files)


def choose_file(
    sources: list[tuple[Path, Path, str, str]],
) -> tuple[Path, Path, str] | None:
    usable = [
        (file_path, root, name, len({item.line for item in find_candidates(source)}))
        for file_path, root, name, source in sources
    ]
    usable = [entry for entry in usable if entry[3]]
    if not usable:
        return None
    if len(usable) == 1:
        file_path, root, name, _ = usable[0]
        return file_path, root, name

    print("Choose a file to practice:\n")
    for index, (file_path, _, name, count) in enumerate(usable, 1):
        print(f"{index:>3}  {name} ({count} practice lines)")
    print("\nEnter a number, or q to leave.")
    while True:
        try:
            answer = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return None
        if answer.lower() in {"q", "quit", "exit"}:
            return None
        try:
            selected = int(answer)
        except ValueError:
            print("Enter a file number, or q to leave.")
            continue
        if 1 <= selected <= len(usable):
            file_path, root, name, _ = usable[selected - 1]
            return file_path, root, name
        print(f"Choose a number from 1 to {len(usable)}, or q to leave.")


def load_drills(path: Path, rounds: int) -> list[Drill] | None:
    if path.is_file():
        source = read_python_file(path)
        if source is None:
            if path.suffix.lower() != ".py":
                print("Whetstone currently works with .py files.", file=sys.stderr)
            else:
                print("No supported comparison or boolean literal found in this file.")
                print("Try a file with ==, !=, <, <=, >, >=, True, or False.")
            return None
        if not find_candidates(source):
            print("No supported changes found in this file’s conditions.")
            return None
        root = path.resolve().parent
        sources = [(path.resolve(), root, path.name, source)]
    elif path.is_dir():
        root = path.resolve()
        sources = []
        for file_path in files_in(path):
            source = read_python_file(file_path)
            if source is not None:
                relative_path = file_path.relative_to(path)
                filename = relative_path.as_posix()
                sources.append((file_path.resolve(), root, filename, source))
        if not any(find_candidates(source) for _, _, _, source in sources):
            print(f"No usable Python files found in {path}.")
            return None
    else:
        print(f"Can't find a file or folder at {path}.", file=sys.stderr)
        return None

    chosen = choose_file(sources)
    if chosen is None:
        return [] if path.is_dir() else None
    file_path, root, filename = chosen
    source = read_python_file(file_path)
    if source is None:
        print(f"Couldn’t read {file_path}.", file=sys.stderr)
        return None

    options = []
    rng = random.SystemRandom()
    by_line: dict[int, list[Mutation]] = {}
    for mutation in find_candidates(source):
        by_line.setdefault(mutation.line, []).append(mutation)
    for mutations in by_line.values():
        options.append(
            (
                filename,
                source,
                rng.choice(mutations),
                root,
                Path(file_path).relative_to(root),
            )
        )

    rng.shuffle(options)
    if not options:
        print("No usable changes found.")
        return None

    if len(options) < rounds:
        print(f"Found {len(options)} different lines for practice.\n")
    return [make_drill(*option) for option in options[:rounds]]


def show_source(source: str) -> None:
    for number, line in enumerate(source.splitlines(), 1):
        print(f"{number:>4}  {line}")


def run_test_command(
    drill: Drill,
    line_number: int,
    corrected_line: str,
    command: list[str],
) -> tuple[bool, str]:
    def ignore_entries(folder: str, names: list[str]) -> set[str]:
        return {
            name for name in names
            if name in SKIP_DIRS or name == ".git" or (Path(folder) / name).is_symlink()
        }

    try:
        with tempfile.TemporaryDirectory(prefix="whetstone-") as temporary:
            project = Path(temporary) / "project"
            shutil.copytree(drill.project_root, project, ignore=ignore_entries)
            target = project / drill.relative_path
            lines = drill.changed_source.splitlines(keepends=True)
            ending = "\n" if lines[line_number - 1].endswith("\n") else ""
            lines[line_number - 1] = corrected_line + ending
            target.write_text("".join(lines), encoding="utf-8")
            try:
                result = subprocess.run(
                    command,
                    cwd=project,
                    capture_output=True,
                    text=True,
                    timeout=60,
                    check=False,
                )
            except FileNotFoundError as error:
                return False, f"Couldn’t start the test command: {error}"
    except subprocess.TimeoutExpired:
        return False, "The test command timed out after 60 seconds."
    except (OSError, shutil.Error) as error:
        return False, f"Couldn’t prepare a temporary project for testing: {error}"

    output = "\n".join((result.stdout + "\n" + result.stderr).splitlines()[-16:]).strip()
    return result.returncode == 0, output


def play_round(
    drill: Drill,
    number: int,
    total: int,
    test_command: list[str] | None,
) -> tuple[bool, bool | None, float] | None:
    print(f"Whetstone / find the change\n{drill.filename}\nround {number} of {total}\n")
    show_source(drill.changed_source)
    print("\nWhich line looks wrong? Enter a line number, or q to leave.")

    started = time.monotonic()
    while True:
        try:
            answer = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nRound left. No result saved.")
            return None

        if answer.lower() in {"q", "quit", "exit"}:
            print("Round left. No result saved.")
            return None
        try:
            guessed_line = int(answer)
        except ValueError:
            print("Enter a line number, or q to leave.")
            continue
        break

    elapsed = time.monotonic() - started
    caught = guessed_line == drill.mutation.line
    source_lines = drill.source.splitlines()
    changed_lines = drill.changed_source.splitlines(keepends=True)
    fixable = 1 <= guessed_line <= len(changed_lines)
    fixed: bool | None = None
    if fixable:
        print(f"\nEnter your corrected line {guessed_line}, or press Enter to skip.")
        try:
            corrected_line = input("> ")
        except (EOFError, KeyboardInterrupt):
            print("\nSkipped the fix.")
            corrected_line = ""
    else:
        print("\nThat line is outside the file, so there’s no fix to enter.")
        corrected_line = ""

    if fixable and corrected_line.strip():
        if test_command:
            fixed, output = run_test_command(
                drill,
                guessed_line,
                corrected_line,
                test_command,
            )
            print("\nTests passed." if fixed else "\nTests failed.")
            if output:
                print(output)
        else:
            fixed = (
                guessed_line == drill.mutation.line
                and corrected_line.strip() == source_lines[guessed_line - 1].strip()
            )
            print("\nFix accepted." if fixed else "\nThat line doesn’t match the original.")

    print()
    if caught:
        print(color(f"Caught it on line {drill.mutation.line} in {elapsed:.1f}s.", "32"))
    else:
        print(f"The change was on line {drill.mutation.line}.")
    original_line = source_lines[drill.mutation.line - 1]
    changed_line = drill.changed_source.splitlines()[drill.mutation.line - 1]
    print(f"  was  {original_line.strip()}")
    print(f"  now  {changed_line.strip()}")
    return caught, fixed, elapsed


def run_session(
    path: Path,
    rounds: int,
    no_history: bool,
    test_command: list[str] | None,
) -> int:
    drills = load_drills(path, rounds)
    if drills is None:
        return 1
    if not drills:
        return 0

    caught_count = 0
    played_count = 0
    total_seconds = 0.0
    for number, drill in enumerate(drills, 1):
        result = play_round(drill, number, len(drills), test_command)
        if result is None:
            break
        caught, fixed, elapsed = result
        caught_count += int(caught)
        played_count += 1
        total_seconds += elapsed
        if not no_history:
            try:
                save_result(drill.filename, elapsed, caught, fixed, drill.mutation.kind)
            except (OSError, sqlite3.Error) as error:
                print(f"Couldn't save your history: {error}", file=sys.stderr)

        if number < len(drills):
            print(f"\nScore so far: {caught_count} of {played_count}.\n")

    if played_count:
        print(
            f"\nSession: {caught_count} of {played_count} caught "
            f"in {total_seconds:.1f}s."
        )
        if not no_history:
            print("Saved locally. Run `whetstone history` to see recent rounds.")
    return 0


def positive_number(value: str) -> int:
    try:
        number = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("enter a whole number") from error
    if number < 1:
        raise argparse.ArgumentTypeError("enter a number greater than zero")
    return number


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="whetstone",
        description="Practice spotting small mistakes in your own Python files.",
    )
    parser.add_argument(
        "path",
        nargs="?",
        help="a Python file or folder to use for practice",
    )
    parser.add_argument(
        "--rounds",
        type=positive_number,
        default=5,
        help="how many different lines to practice (default: 5)",
    )
    parser.add_argument(
        "--no-history",
        action="store_true",
        help="don't save these results",
    )
    parser.add_argument(
        "--test-command",
        help="run this test command against a temporary copy to grade your fix",
    )
    parser.add_argument(
        "--version",
        action="version",
        version="whetstone 0.1.0",
    )
    args = parser.parse_args(argv)

    if args.path is None:
        parser.print_help()
        return 0
    if args.path == "history":
        return show_history()
    command = None
    if args.test_command:
        try:
            command = shlex.split(args.test_command)
        except ValueError as error:
            parser.error(f"invalid test command: {error}")
        if not command:
            parser.error("--test-command needs a command to run")
    return run_session(Path(args.path).expanduser(), args.rounds, args.no_history, command)


if __name__ == "__main__":
    raise SystemExit(main())
