#!/usr/bin/env python3
"""Search the local UAV paper database.

Examples:
    python scripts/search_papers.py --topic SLAM
    python scripts/search_papers.py --keyword forest
    python scripts/search_papers.py --venue ICRA --status read
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


FIELDS = [
    "id",
    "title",
    "authors",
    "year",
    "venue",
    "topic",
    "keywords",
    "pdf_path",
    "bib_path",
    "status",
    "rating",
    "notes_path",
    "summary_path",
    "possible_use",
]


PROJECT_ROOT = Path(__file__).resolve().parents[1]
INDEX_PATH = PROJECT_ROOT / "literature_database" / "paper_index.csv"


def read_rows() -> list[dict[str, str]]:
    if not INDEX_PATH.exists():
        return []
    with INDEX_PATH.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        return [{field: row.get(field, "") for field in FIELDS} for row in reader]


def contains(value: str, query: str) -> bool:
    if not query:
        return True
    return query.lower() in value.lower()


def matches(row: dict[str, str], args: argparse.Namespace) -> bool:
    checks = [
        contains(row["topic"], args.topic),
        contains(row["keywords"], args.keyword),
        contains(row["venue"], args.venue),
        contains(row["year"], args.year),
        contains(row["status"], args.status),
    ]
    if args.text:
        haystack = " ".join(row.get(field, "") for field in FIELDS)
        checks.append(contains(haystack, args.text))
    return all(checks)


def shorten(text: str, width: int) -> str:
    text = text.replace("\n", " ").strip()
    if len(text) <= width:
        return text
    return text[: max(0, width - 3)] + "..."


def print_table(rows: list[dict[str, str]]) -> None:
    if not rows:
        print("No matching papers found.")
        return

    columns = [
        ("id", 34),
        ("year", 6),
        ("venue", 10),
        ("status", 10),
        ("rating", 6),
        ("topic", 22),
        ("title", 55),
    ]
    header = "  ".join(name.upper().ljust(width) for name, width in columns)
    print(header)
    print("-" * len(header))
    for row in rows:
        print("  ".join(shorten(row[name], width).ljust(width) for name, width in columns))
    print(f"\n{len(rows)} paper(s) matched.")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Search paper_index.csv")
    parser.add_argument("--topic", default="", help="Search topic")
    parser.add_argument("--keyword", default="", help="Search keywords")
    parser.add_argument("--venue", default="", help="Search venue")
    parser.add_argument("--year", default="", help="Search year")
    parser.add_argument("--status", default="", help="Search status")
    parser.add_argument("--text", default="", help="Search all fields")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    rows = read_rows()
    results = [row for row in rows if matches(row, args)]
    print_table(results)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

