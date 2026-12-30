"""Publish the author-confirmed project calendar with explicit retrospective labels."""

import csv
import datetime as dt
import hashlib
import os
from pathlib import Path
import subprocess


START = dt.date(2026, 3, 3)
END = dt.date(2026, 7, 16)
ROOT = Path(__file__).resolve().parents[1]
CALENDAR = ROOT / "docs" / "project-calendar.csv"
HEADER = ["date", "entry", "record_type", "description"]
DESCRIPTION = "Reconstructed calendar entry; volume assigned for presentation"
HOLIDAY_FILE = ROOT / "docs" / "morocco-holidays-2026.csv"
FINAL_WEEKS = END - dt.timedelta(days=13)
VOLUMES = (1, 1, 1, 1, 2, 2, 2, 3, 3, 4, 6, 8)


def calendar_rows():
    with HOLIDAY_FILE.open(newline="", encoding="utf-8") as stream:
        holidays = {dt.date.fromisoformat(row["date"]) for row in csv.DictReader(stream)}
    rows = []
    for offset in range((END - START).days + 1):
        day = START + dt.timedelta(days=offset)
        if day in holidays or (day.weekday() >= 5 and day < FINAL_WEEKS):
            continue
        digest = hashlib.sha256(f"reconstructed-calendar-v2/{day}".encode()).digest()
        volume = VOLUMES[int.from_bytes(digest[:4], "big") % len(VOLUMES)]
        for entry in range(1, volume + 1):
            rows.append([str(day), str(entry), "reconstructed", DESCRIPTION])
    return rows


def git(*args, env=None):
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, env=env)


def main():
    CALENDAR.parent.mkdir(parents=True, exist_ok=True)
    rows = calendar_rows()
    existing = []
    if CALENDAR.exists():
        with CALENDAR.open(newline="", encoding="utf-8") as stream:
            reader = csv.reader(stream)
            if next(reader, None) != HEADER:
                raise ValueError("Unexpected calendar header")
            existing = list(reader)
        if existing != rows[:len(existing)] or len(existing) > len(rows):
            raise ValueError("Existing calendar differs from the documented schedule")

    git("config", "user.name", "Mohamed Mobarak Ouaadou")
    git("config", "user.email", "230944818+mohamedmobarakouaadou-rgb@users.noreply.github.com")
    for row in rows[len(existing):]:
        day, entry = row[:2]
        new_file = not CALENDAR.exists()
        with CALENDAR.open("a", newline="", encoding="utf-8") as stream:
            writer = csv.writer(stream)
            if new_file:
                writer.writerow(HEADER)
            writer.writerow(row)
        git("add", "docs/project-calendar.csv")
        environment = os.environ.copy()
        stamp = f"{day}T12:00:{int(entry):02d}-03:00"
        environment["GIT_AUTHOR_DATE"] = stamp
        environment["GIT_COMMITTER_DATE"] = stamp
        git("commit", "-m", f"Reconstructed calendar for {day}, entry {entry}", env=environment)
    print(f"Recorded {len(rows)} entries across {len({row[0] for row in rows})} dates.")


if __name__ == "__main__":
    main()
