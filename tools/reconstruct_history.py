"""Publish the author-confirmed project calendar with explicit retrospective labels."""

import csv
import datetime as dt
import os
from pathlib import Path
import subprocess


START = dt.date(2026, 3, 3)
END = dt.date(2026, 7, 16)
ROOT = Path(__file__).resolve().parents[1]
CALENDAR = ROOT / "docs" / "project-calendar.csv"
HEADER = ["date", "record_type", "description"]
DESCRIPTION = "Author-confirmed project period; reconstructed during publication"


def git(*args, env=None):
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, env=env)


def main():
    CALENDAR.parent.mkdir(parents=True, exist_ok=True)
    days = [START + dt.timedelta(days=i) for i in range((END - START).days + 1)]
    existing = []
    if CALENDAR.exists():
        with CALENDAR.open(newline="", encoding="utf-8") as stream:
            reader = csv.reader(stream)
            if next(reader, None) != HEADER:
                raise ValueError("Unexpected calendar header")
            existing = list(reader)
        expected = [[str(day), "reconstructed", DESCRIPTION] for day in days[:len(existing)]]
        if existing != expected or len(existing) > len(days):
            raise ValueError("Existing calendar differs from the confirmed period")

    git("config", "user.name", "Mohamed Mobarak Ouaadou")
    git("config", "user.email", "230944818+mohamedmobarakouaadou-rgb@users.noreply.github.com")
    for day in days[len(existing):]:
        new_file = not CALENDAR.exists()
        with CALENDAR.open("a", newline="", encoding="utf-8") as stream:
            writer = csv.writer(stream)
            if new_file:
                writer.writerow(HEADER)
            writer.writerow([str(day), "reconstructed", DESCRIPTION])
        git("add", "docs/project-calendar.csv")
        environment = os.environ.copy()
        environment["GIT_AUTHOR_DATE"] = f"{day}T12:00:00-03:00"
        environment["GIT_COMMITTER_DATE"] = f"{day}T12:00:00-03:00"
        git("commit", "-m", f"Reconstructed project calendar for {day}", env=environment)
    print(f"Recorded {len(days)} dates from {START} through {END}.")


if __name__ == "__main__":
    main()
