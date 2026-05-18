#!/usr/bin/env python3
"""Add a paper to the local UAV research database.

This script uses only the Python standard library. It appends one row to
literature_database/paper_index.csv and creates a reading note template.
"""

from __future__ import annotations

import argparse
import csv
import re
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


def slugify(text: str, year: str) -> str:
    """Create a stable paper id from title and year."""
    base = text.lower()
    base = re.sub(r"[^a-z0-9]+", "_", base)
    base = re.sub(r"_+", "_", base).strip("_")
    base = base[:70].strip("_") or "paper"
    return f"{base}_{year}" if year else base


def ensure_index_exists() -> None:
    """Create paper_index.csv with a header if it does not exist."""
    INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
    if not INDEX_PATH.exists():
        with INDEX_PATH.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


def read_rows() -> list[dict[str, str]]:
    ensure_index_exists()
    with INDEX_PATH.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = []
        for row in reader:
            rows.append({field: row.get(field, "") for field in FIELDS})
        return rows


def append_row(row: dict[str, str]) -> None:
    ensure_index_exists()
    with INDEX_PATH.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)


def note_template(row: dict[str, str]) -> str:
    """Return a detailed UAV robotics paper reading template."""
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

Write one sentence that explains the paper's problem, method, and result.

## 2. Research Problem

- What problem does the paper solve?
- What are the inputs and outputs?
- Why is this problem important for UAV robotics?

## 3. Motivation and Gap

- What limitation in previous work motivates this paper?
- What environment or assumption does the paper focus on?
- What gap remains for UAV forest navigation, reconstruction, inspection, or control?

## 4. Method Pipeline

1. Input:
2. Representation:
3. Core algorithm:
4. Planner/controller/reconstruction module:
5. Output:

## 5. Key Equations / Algorithms

### Equations

```latex
% Add important equations here.
```

### Algorithms

- Algorithm name:
- Inputs:
- Outputs:
- Main steps:

## 6. Experiments

| Experiment | Dataset/Platform | Purpose | Result |
|---|---|---|---|
| | | | |

## 7. Baselines and Metrics

| Baseline | Metric | Why it matters | Reported result |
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
- Required code modules:
- Baselines:
- Metrics:
- Visualization:
- 3-day implementation plan:

## 12. Possible ICRA/IROS/RA-L Paper Ideas

| Idea | Hypothesis | Method sketch | Experiment | Venue |
|---|---|---|---|---|
| | | | | |

## 13. Group Meeting Slide Version

### Slide 1: Paper Snapshot

### Slide 2: Problem and Gap

### Slide 3: Method Pipeline

### Slide 4: Experiments

### Slide 5: Limitations

### Slide 6: My Research Ideas and Questions for Prof. Cheng

## Open Questions

- 

## Next Actions

- [ ] Finish first-pass reading
- [ ] Extract equations and algorithm details
- [ ] Create an experiment plan
- [ ] Add one idea to ideas/idea_bank.md
"""


def create_note(row: dict[str, str], force: bool = False) -> None:
    note_path = PROJECT_ROOT / row["notes_path"]
    note_path.parent.mkdir(parents=True, exist_ok=True)
    if note_path.exists() and not force:
        print(f"Note already exists, leaving it unchanged: {note_path}")
        return
    note_path.write_text(note_template(row), encoding="utf-8")
    print(f"Created note: {note_path}")


def warn_missing_file(label: str, path_value: str) -> None:
    """Warn when a referenced PDF or BibTeX file does not exist yet."""
    if not path_value:
        return
    path = PROJECT_ROOT / path_value
    if not path.exists():
        print(f"Warning: {label} does not exist yet: {path}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Add a paper to paper_index.csv")
    parser.add_argument("--id", default="", help="Optional stable id. If omitted, one is generated.")
    parser.add_argument("--title", required=True, help="Paper title")
    parser.add_argument("--authors", default="", help="Authors separated by semicolons")
    parser.add_argument("--year", default="", help="Publication year")
    parser.add_argument("--venue", default="", help="Venue, for example ICRA, IROS, RA-L, RSS, CVPR")
    parser.add_argument("--topic", default="", help="Main topic, for example LiDAR SLAM")
    parser.add_argument("--keywords", default="", help="Keywords separated by semicolons")
    parser.add_argument("--pdf-path", default="", help="Path relative to project root")
    parser.add_argument("--bib-path", default="", help="Path relative to project root")
    parser.add_argument("--status", default="queued", help="queued, reading, read, deep_read, implemented, writing, archive")
    parser.add_argument("--rating", default="", help="1 to 5, or leave blank")
    parser.add_argument("--notes-path", default="", help="Optional note path relative to project root")
    parser.add_argument("--summary-path", default="", help="Optional summary path relative to project root")
    parser.add_argument("--possible-use", default="", help="How this paper may support your research")
    parser.add_argument("--force-note", action="store_true", help="Overwrite an existing note file")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    paper_id = args.id.strip() or slugify(args.title, args.year)
    notes_path = args.notes_path.strip() or f"papers/notes/{paper_id}.md"
    summary_path = args.summary_path.strip() or f"papers/summaries/{paper_id}_summary.md"

    rows = read_rows()
    if any(row["id"] == paper_id for row in rows):
        print(f"Error: paper id already exists in paper_index.csv: {paper_id}", file=sys.stderr)
        return 1

    row = {
        "id": paper_id,
        "title": args.title.strip(),
        "authors": args.authors.strip(),
        "year": args.year.strip(),
        "venue": args.venue.strip(),
        "topic": args.topic.strip(),
        "keywords": args.keywords.strip(),
        "pdf_path": args.pdf_path.strip(),
        "bib_path": args.bib_path.strip(),
        "status": args.status.strip() or "queued",
        "rating": args.rating.strip(),
        "notes_path": notes_path,
        "summary_path": summary_path,
        "possible_use": args.possible_use.strip(),
    }

    append_row(row)
    create_note(row, force=args.force_note)
    warn_missing_file("PDF", row["pdf_path"])
    warn_missing_file("BibTeX", row["bib_path"])
    print(f"Added paper: {paper_id}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

