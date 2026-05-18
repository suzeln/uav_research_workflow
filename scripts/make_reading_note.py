#!/usr/bin/env python3
"""Create a Markdown reading note template for a paper id."""

from __future__ import annotations

import argparse
import csv
import sys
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


def read_rows() -> list[dict[str, str]]:
    if not INDEX_PATH.exists():
        return []
    with INDEX_PATH.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        return [{field: row.get(field, "") for field in FIELDS} for row in reader]


def find_row(paper_id: str) -> dict[str, str] | None:
    for row in read_rows():
        if row["id"] == paper_id:
            return row
    return None


def fallback_row(paper_id: str, title: str) -> dict[str, str]:
    return {
        "id": paper_id,
        "title": title or paper_id,
        "authors": "",
        "year": "",
        "venue": "",
        "topic": "",
        "keywords": "",
        "pdf_path": "",
        "bib_path": "",
        "status": "queued",
        "rating": "",
        "notes_path": f"papers/notes/{paper_id}.md",
        "summary_path": f"papers/summaries/{paper_id}_summary.md",
        "possible_use": "",
    }


def build_note(row: dict[str, str]) -> str:
    today = date.today().isoformat()
    return f"""# Paper Note: {row['title']}

## Metadata

- ID: {row['id']}
- Authors: {row['authors']}
- Year: {row['year']}
- Venue: {row['venue']}
- Topic: {row['topic']}
- Keywords: {row['keywords']}
- PDF: {row['pdf_path']}
- BibTeX: {row['bib_path']}
- Status: {row['status']}
- Rating: {row['rating']}
- Created: {today}
- Possible use: {row['possible_use']}

## 1. One-Sentence Summary


## 2. Research Problem

- Problem:
- Inputs:
- Outputs:
- Why important for UAV robotics:

## 3. Motivation and Gap

- Motivation:
- Gap:
- Missing piece for my research:

## 4. Method Pipeline

1.
2.
3.
4.

## 5. Key Equations / Algorithms

### Equations

```latex
% Add equations here.
```

### Algorithms

- Name:
- Inputs:
- Outputs:
- Main steps:

## 6. Experiments

| Experiment | Dataset/Platform | Purpose | Result |
|---|---|---|---|
| | | | |

## 7. Baselines and Metrics

| Baseline | Metric | Result | Comment |
|---|---|---|---|
| | | | |

## 8. Strengths

- 

## 9. Limitations

- 

## 10. Connection to My PhD Research

- UAV 3D reconstruction:
- Forest UAV navigation:
- Obstacle avoidance and control:
- LiDAR/vision-based reconstruction:
- Construction-site inspection:
- Point cloud and CAD/DXF comparison:

## 11. Reproducibility Plan

- Minimum reproducible experiment:
- Required data:
- Code modules:
- Baselines:
- Metrics:
- Visualization plan:
- 3-day plan:

## 12. Possible ICRA/IROS/RA-L Paper Ideas

| Idea | Hypothesis | Method | Experiment | Venue |
|---|---|---|---|---|
| | | | | |

## 13. Group Meeting Slide Version

- Slide 1:
- Slide 2:
- Slide 3:
- Slide 4:
- Slide 5:
- Slide 6:
"""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create a reading note template")
    parser.add_argument("paper_id", help="Paper id from paper_index.csv")
    parser.add_argument("--title", default="", help="Title to use if id is not in the database")
    parser.add_argument("--force", action="store_true", help="Overwrite existing note")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    row = find_row(args.paper_id) or fallback_row(args.paper_id, args.title)
    note_path = PROJECT_ROOT / row["notes_path"]
    note_path.parent.mkdir(parents=True, exist_ok=True)

    if note_path.exists() and not args.force:
        print(f"Note already exists: {note_path}")
        print("Use --force to overwrite it.")
        return 0

    if not find_row(args.paper_id):
        print(f"Warning: {args.paper_id} is not in paper_index.csv. Creating note only.", file=sys.stderr)

    note_path.write_text(build_note(row), encoding="utf-8")
    print(f"Created note: {note_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

