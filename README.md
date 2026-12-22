# UAV Robotics — Research Workflow & Portfolio

Research tools for **reliable autonomous aerial robotics**, with an emphasis on how sensing, estimation and planning interact in complex environments. This repository documents a repeatable path from reading a paper to designing a falsifiable experiment and presenting the evidence.

## Research interests

- **Active perception and decision-making:** choosing informative observations under incomplete sensing and limited resources.
- **Motion planning and trajectory optimization:** connecting geometric feasibility, robot dynamics and measurable task outcomes.
- **LiDAR-based perception and 3D reconstruction:** converting observations into structured, inspectable environmental records.
- **Robot learning:** exploring when learned components add value beyond strong geometric and optimization-based baselines.

These are research interests, not claims of completed algorithms or validated flight performance.

## Selected public work

| Project | What to inspect | Evidence boundary |
|---|---|---|
| [TreeTwin](https://github.com/suzeln/treesurvey) · [Live demo](https://suzeln.github.io/treesurvey/) | Browser-based individual-tree records, point-cloud/QSM/3DGS visualization, and documented data preparation | Public survey derivatives; unverified species and health fields and future UAV modules are explicitly marked |
| [Cutoff-aware Tree Inventory Replay](examples/tree-evidence-replay/) | Publication-time vs revision-aware replay; one command, seven tests, 12 paired scenarios and complete CSV results | Original synthetic software demonstration; no physical perception, flight or field accuracy claim |
| [UAV Research Workflow](https://github.com/suzeln/uav_research_workflow) | Paper index, reading notes, experiment-plan templates, and local Python tools | Research organization and reproducibility tools, not an autonomous flight system |

## Reproducibility checklist for future portfolio demonstrations

Every standalone demonstration should include:

1. A single command to reproduce the result and an explicit environment.
2. A credible baseline and the proposed method run from identical initial conditions.
3. A result table covering every declared case, including failures.
4. A concise failure timeline, matched comparison, and an honest limitation.
5. Clear provenance: only material permitted for public release; synthetic fixtures clearly labeled as such.

For a new project, first publish only a reviewed reproducible example. Do not treat a rendered visualization, a correct estimate at an earlier time, or a synthetic experiment as proof of real-world deployment.

## Research workflow

The workflow uses local files only:

- Markdown for notes, ideas, summaries, and writing drafts
- CSV for the paper database
- BibTeX for citations
- Python standard library scripts for small automation tasks

No paid API or external service is required by default.

## Folder Map

```text
uav_research_workflow/
├── papers/
│   ├── pdfs/          # Put PDF files here
│   ├── bibtex/        # Put .bib files here
│   ├── notes/         # One detailed reading note per paper
│   ├── summaries/     # Short summaries and weekly outputs
│   └── reading_queue.md
├── literature_database/
│   ├── paper_index.csv
│   ├── topic_map.md
│   ├── venue_map.md
│   └── keywords.md
├── ideas/
│   ├── idea_bank.md
│   ├── research_questions.md
│   └── experiment_candidates.md
├── experiments_from_papers/
│   ├── README.md
│   └── template_experiment_plan.md
├── writing/
│   ├── literature_review_template.md
│   ├── method_writing_template.md
│   ├── related_work_template.md
│   └── group_meeting_slide_template.md
├── scripts/
│   ├── add_paper.py
│   ├── search_papers.py
│   ├── make_reading_note.py
│   └── export_weekly_summary.py
├── skills/
│   └── local Codex skill instructions
└── examples/
    └── example outputs
```

## Quick Start in VS Code

1. Open VS Code in the parent folder:

```powershell
git clone https://github.com/suzeln/uav_research_workflow.git
cd uav_research_workflow
code .
```

2. Put paper PDFs into:

```text
papers/pdfs/
```

3. Put BibTeX entries into:

```text
papers/bibtex/
```

4. Add a paper to the CSV database and automatically create a reading note:

```powershell
python .\scripts\add_paper.py --title "LOAM: Lidar Odometry and Mapping in Real-time" --authors "Ji Zhang; Sanjiv Singh" --year 2014 --venue "RSS" --topic "LiDAR SLAM" --keywords "LiDAR; odometry; mapping; point cloud" --pdf-path "papers/pdfs/loam_2014.pdf" --bib-path "papers/bibtex/loam_2014.bib" --status "queued" --rating "" --possible-use "Baseline for UAV LiDAR mapping and reconstruction"
```

5. Search papers by topic, keyword, venue, year, or reading status:

```powershell
python .\scripts\search_papers.py --topic "SLAM"
python .\scripts\search_papers.py --keyword "forest"
python .\scripts\search_papers.py --venue "RA-L"
python .\scripts\search_papers.py --year 2021
python .\scripts\search_papers.py --status "queued"
```

6. Generate or regenerate a reading note template for a paper id:

```powershell
python .\scripts\make_reading_note.py loam_lidar_odometry_and_mapping_in_real_time_2014
```

7. Export a weekly summary:

```powershell
python .\scripts\export_weekly_summary.py
```

On WSL2 or Ubuntu, use the same commands with forward slashes:

```bash
git clone https://github.com/suzeln/uav_research_workflow.git
cd uav_research_workflow
python3 scripts/add_paper.py --title "Paper Title" --authors "Author A; Author B" --year 2026 --venue "ICRA" --topic "UAV reconstruction"
python3 scripts/search_papers.py --keyword forest
python3 scripts/export_weekly_summary.py
```

## Daily Research Loop

Use this loop for each important paper:

1. Save the PDF in `papers/pdfs/`.
2. Save the BibTeX in `papers/bibtex/`.
3. Run `add_paper.py`.
4. Read the paper and fill the generated note in `papers/notes/`.
5. Ask Codex to use `skills/uav_robotics_paper_reader/SKILL.md`.
6. Convert the paper into:
   - a group meeting note,
   - a literature review paragraph,
   - an experiment plan,
   - a LaTeX method draft,
   - an ICRA/IROS/RA-L paper idea.
7. Move promising ideas into `ideas/idea_bank.md` and experiments into `ideas/experiment_candidates.md`.
8. At the end of the week, run `export_weekly_summary.py`.

## Recommended Status Values

Use consistent status labels in `paper_index.csv`:

- `queued`: saved but not read
- `reading`: currently reading
- `read`: finished first-pass reading
- `deep_read`: method or equations need deeper analysis
- `implemented`: reproduced or partially reproduced
- `writing`: used in related work or method draft
- `archive`: not currently useful

## Recommended Rating Scale

- `5`: must know, central to PhD topic
- `4`: very useful, likely in related work or experiments
- `3`: useful background
- `2`: peripheral
- `1`: not useful now

## How to Use the Skills with Codex

The local skills in `skills/` are plain Markdown instructions. In VS Code, you can ask Codex:

```text
Use skills/uav_robotics_paper_reader/SKILL.md to analyze papers/notes/my_paper.md and produce a research-grade summary.
```

```text
Use skills/paper_to_experiment/SKILL.md to convert this paper note into a 3-day reproducible UAV reconstruction experiment.
```

```text
Use skills/paper_to_latex_method/SKILL.md to draft the method section for adapting this approach to UAV forest obstacle avoidance.
```

```text
Use skills/literature_review_builder/SKILL.md to turn these five notes into a related work paragraph for an ICRA-style paper.
```

```text
Use skills/weekly_research_summarizer/SKILL.md and papers/notes/ to prepare questions for Prof. Cheng.
```

## File Naming Convention

Use lowercase ids with underscores:

```text
firstauthor_shorttitle_year
```

Examples:

```text
zhang_loam_2014
oleynikova_voxblox_2017
zhou_fuel_2021
```

The scripts can also generate an id automatically from title and year.

## What Counts as a Good Paper Note

A good note should answer:

- What problem does the paper solve?
- Why is the problem hard for UAVs?
- What is the method pipeline?
- What are the key equations, losses, planners, controllers, mapping modules, or data structures?
- What experiments prove the claim?
- What are the baselines and metrics?
- What assumptions may break in forests, construction sites, cluttered scenes, or GPS-denied environments?
- What minimum experiment can I reproduce in 3 days?
- How can this become a PhD research question?
- How can I explain this in a group meeting?

## Example Outputs

See:

- `examples/example_paper_note.md`
- `examples/example_experiment_plan.md`
- `examples/example_weekly_summary.md`

## Maintenance Tips

- Keep `paper_index.csv` small and clean. It is the source of truth.
- Keep one note per paper.
- Do not wait until a note is perfect. Write a rough version first, then ask Codex to refine it.
- Put every potential research idea into `ideas/idea_bank.md`, even if it is weak at first.
- Prioritize at most one paper per week that materially changes an experiment design; archive the rest.
- Review `ideas/research_questions.md` before meeting Prof. Cheng.

