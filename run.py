"""Pick a year and a day and run its solution.

Usage:
    python run.py            ask for the year and the day
    python run.py 2026       ask for the day in 2026
    python run.py 2026 3     run day 3 of 2026 directly

Each year is a folder like "2026", and each day inside it is a folder like
"Day 3" with a solution.py and an input file. If a day folder has no
solution.py yet, one is created from template.py.
"""

import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "template.py"
YEAR_PATTERN = re.compile(r"^\d{4}$")
DAY_PATTERN = re.compile(r"^Day (\d+)$")


def find_years():
    return sorted(
        int(folder.name)
        for folder in ROOT.iterdir()
        if folder.is_dir() and YEAR_PATTERN.match(folder.name)
    )


def find_days(year_folder):
    days = {}
    if year_folder.exists():
        for folder in year_folder.iterdir():
            match = DAY_PATTERN.match(folder.name)
            if folder.is_dir() and match:
                days[int(match.group(1))] = folder
    return dict(sorted(days.items()))


def ask(prompt):
    choice = input(prompt).strip()
    if choice.lower() in ("q", "quit", "exit"):
        sys.exit(0)
    return choice


def ask_for_year(years):
    default = years[-1] if years else date.today().year
    print("Available years:", ", ".join(map(str, years)) or "none yet")
    while True:
        choice = ask(f"Which year? (empty for {default}, q to quit): ")
        if not choice:
            return default
        if YEAR_PATTERN.match(choice):
            return int(choice)
        print("Please enter a four digit year.")


def ask_for_day(year, days):
    print(f"\nDays in {year}:")
    for number, folder in days.items():
        status = "solution" if (folder / "solution.py").exists() else "no solution yet"
        has_input = "input" if (folder / "input").exists() else "no input"
        print(f"  {number:>2}  ({status}, {has_input})")
    if not days:
        print("  none yet")

    while True:
        choice = ask("Which day? (number, 'new' for the next day, q to quit): ")
        if choice.lower() == "new":
            return (max(days) + 1) if days else 1
        if choice.isdigit():
            return int(choice)
        print("Please enter a number.")


def prepare_day(year, number, days):
    folder = days.get(number, ROOT / str(year) / f"Day {number}")
    folder.mkdir(parents=True, exist_ok=True)
    solution = folder / "solution.py"
    if not solution.exists():
        shutil.copy(TEMPLATE, solution)
        print(f"Created {solution.relative_to(ROOT)} from template.")
    if not (folder / "input").exists():
        print(f"Note: {folder.relative_to(ROOT)} has no input file yet.")
    return solution


def main():
    args = sys.argv[1:]
    year = int(args[0]) if args else ask_for_year(find_years())
    days = find_days(ROOT / str(year))
    number = int(args[1]) if len(args) > 1 else ask_for_day(year, days)

    solution = prepare_day(year, number, days)
    print(f"Running {year} Day {number}\n", flush=True)
    result = subprocess.run([sys.executable, solution.name], cwd=solution.parent)
    sys.exit(result.returncode)


if __name__ == "__main__":
    main()
