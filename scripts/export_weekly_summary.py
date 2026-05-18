#!/usr/bin/env python3
"""Export a weekly research summary from the paper index and notes.

The script is intentionally simple. It does not try to understand every note.
It extracts a few useful sections when headings match the provided templates.
"""

from __future__ import annotations

import argparse
import csv
from datetime import date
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
SUMMARY_DIR = PROJECT_ROOT / "papers" / "summaries"


def read_rows() -> list[dict[str, str]]:
    if not INDEX_PATH.exists():
        return []
    with INDEX_PATH.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        return [{field: row.get(field, "") for field in FIELDS} for row in reader]


def extract_section(text: str, heading_fragment: str, max_lines: int = 8) -> list[str]:
    """Extract lines under a Markdown heading containing heading_fragment."""
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if line.lstrip("# ").lower().startswith(heading_fragment.lower()):
            start = i + 1
            break
    if start is None:
        return []

    extracted: list[str] = []
    for line in lines[start:]:
        # Stop at the next second-level Markdown heading, even if the section
        # we were trying to extract is still empty.
        if line.startswith("## "):
            break
        if line.strip():
            extracted.append(line.rstrip())
        if len(extracted) >= max_lines:
            break
    return extracted


def read_note(row: dict[str, str]) -> str:
    note_path = PROJECT_ROOT / row["notes_path"]
    if not note_path.exists():
        return ""
    return note_path.read_text(encoding="utf-8", errors="replace")


def selected_rows(rows: list[dict[str, str]], statuses: set[str], include_all: bool) -> list[dict[str, str]]:
    if include_all:
        return rows
    return [row for row in rows if row["status"] in statuses]


def bullet_lines(lines: list[str], fallback: str) -> str:
    cleaned = []
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped == "-":
            continue
        # Ignore untouched template placeholders such as "- Required data:".
        if stripped.startswith("- ") and stripped.endswith(":"):
            continue
        cleaned.append(line)
    if not cleaned:
        return f"- {fallback}"
    return "\n".join(line if line.startswith("-") else f"- {line}" for line in cleaned)


def build_summary(rows: list[dict[str, str]], week: str) -> str:
    papers_table = [
        "| Paper | Topic | Status | Main Takeaway |",
        "|---|---|---|---|",
    ]
    learned: list[str] = []
    gaps: list[str] = []
    experiments: list[str] = []

    for row in rows:
        note = read_note(row)
        summary = extract_section(note, "1. one-sentence summary", max_lines=3)
        limitations = extract_section(note, "9. limitations", max_lines=5)
        repro = extract_section(note, "11. reproducibility plan", max_lines=6)

        takeaway = " ".join(summary).strip() or row["possible_use"] or "Need to finish note."
        papers_table.append(
            f"| {row['id']} | {row['topic']} | {row['status']} | {takeaway} |"
        )

        if summary:
            learned.extend(summary[:2])
        if limitations:
            gaps.extend(limitations[:3])
        if repro:
            experiments.extend(repro[:4])

    today = date.today().isoformat()
    return f"""# Weekly Research Summary: {week}

Generated: {today}

## 1. Papers Read This Week

{chr(10).join(papers_table)}

## 2. Main Ideas Learned

{bullet_lines(learned, "Fill this after reading notes.")}

## 3. Possible Research Gaps

{bullet_lines(gaps, "Identify gaps from paper limitations.")}

## 4. Experiments to Try Next Week

{bullet_lines(experiments, "Choose one 3-day experiment from the notes.")}

## 5. Writing Outputs Generated

- Paper notes:
- Literature review paragraphs:
- Method drafts:
- Group meeting slides:
- Experiment plans:

## 6. Questions to Discuss with Prof. Cheng

1. Which research gap is most aligned with our lab direction?
2. Which minimum experiment should I implement first?
3. What baseline would be most convincing for ICRA/IROS/RA-L reviewers?
4. Should I prioritize forest UAV navigation, active reconstruction, or construction inspection next week?

## 7. Plan for Next Week

- Read 2 to 3 high-priority papers.
- Convert 1 paper into an experiment plan.
- Generate 1 related work paragraph.
- Prepare 1 figure or visualization for group discussion.
"""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Export weekly research summary")
    parser.add_argument("--week", default="", help="Date range, for example 2026-05-18_to_2026-05-24")
    parser.add_argument("--status", action="append", default=[], help="Include status. Can be repeated.")
    parser.add_argument("--all", action="store_true", help="Include all papers")
    parser.add_argument("--output", default="", help="Output path relative to project root")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    week = args.week or f"week_ending_{date.today().isoformat()}"
    statuses = set(args.status or ["reading", "read", "deep_read", "implemented", "writing"])
    rows = selected_rows(read_rows(), statuses, include_all=args.all)

    output_path = PROJECT_ROOT / args.output if args.output else SUMMARY_DIR / f"weekly_summary_{date.today().isoformat()}.md"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(build_summary(rows, week), encoding="utf-8")

    print(f"Exported weekly summary: {output_path}")
    print(f"Included {len(rows)} paper(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
