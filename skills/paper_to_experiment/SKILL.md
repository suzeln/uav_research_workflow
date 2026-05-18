# name

paper_to_experiment

# description

Convert a research paper or reading note into a small reproducible experiment that can be implemented locally. The goal is to extract one core mechanism from the paper and test it with clear data, baselines, metrics, and visualizations.

# when to use

Use this skill when the user says:

- convert this paper into an experiment,
- make a reproducibility plan,
- design a 3-day implementation,
- turn this UAV/SLAM/reconstruction/planning paper into something I can test,
- or prepare experiments for a future ICRA/IROS/RA-L paper.

# input format

```text
Paper title:
Paper note path or summary:
Core method:
Available data:
Available code:
Target research direction:
Time budget:
```

If the user provides only a title or abstract, generate a conservative experiment and clearly mark assumptions.

# output format

Produce Markdown with these sections:

1. Minimum reproducible experiment
2. Required data
3. Required code modules
4. Evaluation metrics
5. Baselines
6. Visualization plan
7. 3-day implementation plan
8. Risks and simplifications

# step-by-step instructions

1. Identify the smallest mechanism worth testing:
   - map update,
   - viewpoint utility,
   - planner,
   - controller,
   - reconstruction metric,
   - point cloud comparison,
   - scan matching step,
   - uncertainty model.
2. Reduce the paper to a minimum reproducible experiment.
3. Decide which data can be synthetic and which must be real.
4. Define one primary metric and two secondary metrics.
5. Pick at least two baselines:
   - a simple heuristic,
   - a common method from the literature,
   - or an ablation of the proposed method.
6. Define expected plots and debug visualizations.
7. Write a 3-day implementation plan with concrete milestones.
8. State risks and simplifications honestly.
9. Explain how the result could become part of a future paper.

# style requirements

- Keep the experiment small enough to begin immediately.
- Prefer standard file formats: CSV, PLY, LAS/LAZ if available, TXT, PNG, Markdown.
- Avoid requiring real UAV flight for the first test.
- Use synthetic maps when possible.
- Make baselines fair and simple.
- Make metrics computable without external paid tools.
- Write tasks as checkboxes when useful.

# UAV-specific research focus

Prioritize experiments involving:

- UAV reconstruction quality,
- forest clutter and thin obstacles,
- LiDAR or vision mapping,
- obstacle avoidance safety,
- active viewpoint selection,
- CAD/DXF-guided inspection,
- point cloud comparison,
- onboard runtime limits,
- planner failure cases.

# output template

```markdown
# Experiment Plan: [Paper or Idea]

## 1. Minimum Reproducible Experiment

- Core mechanism:
- Simplified setup:
- Input:
- Output:
- Success criterion:

## 2. Required Data

| Data | Source | Format | Required? |
|---|---|---|---|
| | | | |

## 3. Required Code Modules

- Data loader:
- Environment/map:
- Method:
- Baseline:
- Metrics:
- Visualization:

## 4. Evaluation Metrics

- Primary metric:
- Secondary metric 1:
- Secondary metric 2:
- Runtime metric:

## 5. Baselines

| Baseline | Description | Why fair |
|---|---|---|
| | | |

## 6. Visualization Plan

- Main result figure:
- Failure case figure:
- Debug visualization:
- Group meeting figure:

## 7. 3-Day Implementation Plan

### Day 1
- [ ] 

### Day 2
- [ ] 

### Day 3
- [ ] 

## 8. Risks and Simplifications

- Risk:
- Simplification:
- Backup:

## Possible Future Paper Angle

- Hypothesis:
- Contribution:
- Venue:
```

