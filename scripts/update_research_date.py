#!/usr/bin/env python3
"""Stamp the research page with the current month and year."""

from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
MONTHS = (
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
)
PATTERN = re.compile(r"Updated on [A-Z][a-z]{2} \d{4}")
FILES = (
    ROOT / "research.qmd",
    ROOT / "docs" / "research.html",
    ROOT / "docs" / "search.json",
)


def current_stamp() -> str:
    now = datetime.now(ZoneInfo("Asia/Shanghai"))
    return f"Updated on {MONTHS[now.month - 1]} {now.year}"


def main() -> None:
    stamp = current_stamp()
    changed = False
    for path in FILES:
        text = path.read_text(encoding="utf-8")
        updated, count = PATTERN.subn(stamp, text)
        if count == 0:
            raise SystemExit(f"No update date found in {path.relative_to(ROOT)}")
        if updated != text:
            path.write_text(updated, encoding="utf-8")
            changed = True
            print(f"updated {path.relative_to(ROOT)} -> {stamp}")
        else:
            print(f"unchanged {path.relative_to(ROOT)} ({stamp})")
    if not changed:
        print("date already current")


if __name__ == "__main__":
    main()
