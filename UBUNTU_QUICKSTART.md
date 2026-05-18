# Ubuntu / WSL2 Quick Start

This workflow is designed to run with the Python standard library only.

## 1. Clone the repository

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

## 2. Check Python

```bash
python3 --version
```

Python 3.9 or newer is recommended.

## 3. Add a paper

```bash
python3 scripts/add_paper.py \
  --title "Your First UAV Paper Title" \
  --authors "Author One; Author Two" \
  --year 2026 \
  --venue "ICRA" \
  --topic "UAV 3D Reconstruction" \
  --keywords "UAV; reconstruction; SLAM; LiDAR" \
  --pdf-path "papers/pdfs/your_first_paper.pdf" \
  --bib-path "papers/bibtex/your_first_paper.bib" \
  --status "queued" \
  --rating "5" \
  --possible-use "Core paper for PhD research direction"
```

## 4. Search the database

```bash
python3 scripts/search_papers.py --keyword forest
python3 scripts/search_papers.py --topic SLAM
python3 scripts/search_papers.py --venue ICRA
```

## 5. Generate a reading note

```bash
python3 scripts/make_reading_note.py zhang_loam_2014
```

## 6. Export a weekly summary

```bash
python3 scripts/export_weekly_summary.py --all
```

## 7. Recommended Ubuntu workflow

1. Store PDFs locally in `papers/pdfs/`.
2. Store BibTeX files in `papers/bibtex/`.
3. Track paper metadata in `literature_database/paper_index.csv`.
4. Write one note per paper in `papers/notes/`.
5. Use the `skills/` folder as Codex prompts for reading, experiment planning, LaTeX method writing, literature review, and weekly summaries.

PDF files are ignored by Git by default because they can be large or copyrighted. If you want to track a specific PDF, remove or modify the `papers/pdfs/*` rule in `.gitignore`.

