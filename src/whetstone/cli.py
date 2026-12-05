from __future__ import annotations

import argparse
import io
import os
import random
import sqlite3
import sys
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
    "node_modules",
    "venv",
}


@dataclass(frozen=True)
class Mutation:
    line: int
    column: int
    before: str
    after: str


@dataclass(frozen=True)
class Drill:
    filename: str
    source: str
    changed_source: str
    mutation: Mutation


def find_candidates(source: str) -> list[Mutation]:
    """find tokens we can change without touching strings or comments."""
    if not source:
        return []

    found = []
    tokens = tokenize.generate_tokens(io.StringIO(source).readline)
    try:
        for token in tokens:
            if token.type not in {tokenize.OP, tokenize.NAME}:
                continue
            replacement = CHANGES.get(token.string)
            if replacement is not None:
                row, column = token.start
                found.append(Mutation(row, column, token.string, replacement))
    except (tokenize.TokenError, IndentationError):
        return []

    return found


def make_drill(filename: str, source: str, mutation: Mutation) -> Drill:
    lines = source.splitlines(keepends=True)
    line = lines[mutation.line - 1]
    lines[mutation.line - 1] = (
        line[: mutation.column]
        + mutation.after
        + line[mutation.column + len(mutation.before) :]
    )
    return Drill(filename, source, "".join(lines), mutation)


def history_path() -> Path:
    data_home = os.environ.get("XDG_DATA_HOME")
    root = Path(data_home) if data_home else Path.home() / ".local" / "share"
    return root / "whetstone" / "history.sqlite3"


def save_result(filename: str, elapsed: float, caught: bool) -> None:
    path = history_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as db:
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS attempts (
                id INTEGER PRIMARY KEY,
                played_at TEXT NOT NULL,
                filename TEXT NOT NULL,
                seconds REAL NOT NULL,
                caught INTEGER NOT NULL
            )
            """
        )
        db.execute(
            "INSERT INTO attempts (played_at, filename, seconds, caught) "
            "VALUES (?, ?, ?, ?)",
            (
                datetime.now(timezone.utc).isoformat(timespec="seconds"),
                filename,
                elapsed,
                int(caught),
            ),
        )


def show_history() -> int:
    path = history_path()
    if not path.exists():
        print("No rounds saved yet.")
        return 0

    try:
        with sqlite3.connect(path) as db:
            rows = db.execute(
                "SELECT played_at, filename, seconds, caught "
                "FROM attempts ORDER BY id DESC LIMIT 12"
            ).fetchall()
            total, caught = db.execute(
                "SELECT COUNT(*), COALESCE(SUM(caught), 0) FROM attempts"
            ).fetchone()
    except sqlite3.Error as error:
        print(f"Couldn't read your history: {error}", file=sys.stderr)
        return 2

    if not rows:
        print("No rounds saved yet.")
        return 0

    print(f"{caught} of {total} caught")
    print()
    for played_at, filename, seconds, was_caught in rows:
        stamp = played_at.replace("T", " ").replace("+00:00", " UTC")
        result = "caught" if was_caught else "missed"
        print(f"{stamp}  {result:6}  {seconds:5.1f}s  {filename}")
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
    if not find_candidates(source):
        return None
    return source


def files_in(folder: Path) -> list[Path]:
    files = []
    for root, directories, names in os.walk(folder):
        directories[:] = sorted(name for name in directories if name not in SKIP_DIRS)
        for name in names:
            if name.endswith(".py"):
                files.append(Path(root) / name)
    return sorted(files)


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
        sources = [(path.name, source)]
    elif path.is_dir():
        sources = []
        for file_path in files_in(path):
            source = read_python_file(file_path)
            if source is not None:
                filename = file_path.relative_to(path).as_posix()
                sources.append((filename, source))
        if not sources:
            print(f"No usable Python files found in {path}.")
            return None
    else:
        print(f"Can't find a file or folder at {path}.", file=sys.stderr)
        return None

    options = []
    rng = random.SystemRandom()
    for filename, source in sources:
        by_line: dict[int, list[Mutation]] = {}
        for mutation in find_candidates(source):
            by_line.setdefault(mutation.line, []).append(mutation)
        for mutations in by_line.values():
            options.append((filename, source, rng.choice(mutations)))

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


def play_round(drill: Drill, number: int, total: int) -> tuple[bool, float] | None:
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
    print()
    if caught:
        print(color(f"Caught it on line {drill.mutation.line} in {elapsed:.1f}s.", "32"))
    else:
        print(f"The change was on line {drill.mutation.line}.")

    original_line = drill.source.splitlines()[drill.mutation.line - 1]
    changed_line = drill.changed_source.splitlines()[drill.mutation.line - 1]
    print(f"  was  {original_line.strip()}")
    print(f"  now  {changed_line.strip()}")
    return caught, elapsed


def run_session(path: Path, rounds: int, no_history: bool) -> int:
    drills = load_drills(path, rounds)
    if drills is None:
        return 1

    caught_count = 0
    played_count = 0
    total_seconds = 0.0
    for number, drill in enumerate(drills, 1):
        result = play_round(drill, number, len(drills))
        if result is None:
            break
        caught, elapsed = result
        caught_count += int(caught)
        played_count += 1
        total_seconds += elapsed
        if not no_history:
            try:
                save_result(drill.filename, elapsed, caught)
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
    return run_session(Path(args.path).expanduser(), args.rounds, args.no_history)


if __name__ == "__main__":
    raise SystemExit(main())
