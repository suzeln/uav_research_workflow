# name

uav_robotics_paper_reader

# description

Read and analyze a robotics, UAV, SLAM, reconstruction, obstacle avoidance, control, planning, or construction robotics paper. Convert the paper into a structured research note that supports PhD-level understanding, experiment design, group meeting discussion, and future ICRA/IROS/RA-L/TRO/IJRR/CVPR-related writing.

# when to use

Use this skill when the user provides:

- a paper PDF,
- a paper title and abstract,
- a paper reading note,
- copied paper text,
- BibTeX plus notes,
- or asks to understand a UAV robotics paper.

This is the default skill for first-pass and deep-pass paper reading.

# input format

Preferred input:

```text
Paper title:
Authors:
Venue/year:
PDF path or note path:
Abstract:
Main sections or copied excerpts:
User research interest:
```

Minimal input:

```text
Title:
Abstract or rough summary:
```

If equations, algorithms, figures, or experiments are missing, state that they are missing and infer cautiously.

# output format

Produce a Markdown note with exactly these sections:

1. One-sentence summary
2. Research problem
3. Motivation and gap
4. Method pipeline
5. Key equations / algorithms
6. Experiments
7. Baselines and metrics
8. Strengths
9. Limitations
10. Connection to my PhD research
11. Reproducibility plan
12. Possible ICRA/IROS/RA-L paper ideas
13. Group meeting slide version

# step-by-step instructions

1. Identify the paper type:
   - perception,
   - SLAM,
   - mapping,
   - reconstruction,
   - active perception,
   - planning,
   - control,
   - construction inspection,
   - or benchmark/dataset.
2. Extract the core robotics problem in one sentence.
3. Explain why the problem is hard for UAVs:
   - limited payload,
   - onboard compute,
   - flight dynamics,
   - safety,
   - localization drift,
   - occlusion,
   - incomplete maps,
   - GPS-denied operation,
   - thin obstacles,
   - changing lighting,
   - construction-site clutter.
4. Reconstruct the method pipeline from inputs to outputs.
5. List the most important equations, objectives, map updates, algorithms, planners, controllers, losses, or data structures.
6. Summarize experiments:
   - datasets,
   - simulated or real robot platform,
   - sensors,
   - baselines,
   - metrics,
   - ablations,
   - runtime,
   - failure cases.
7. Evaluate reviewer-facing strengths and weaknesses.
8. Translate the paper into the user's PhD themes:
   - UAV-based 3D reconstruction,
   - forest UAV navigation,
   - obstacle avoidance and control,
   - LiDAR/vision mapping,
   - active reconstruction,
   - viewpoint planning,
   - construction inspection,
   - point cloud and CAD/DXF comparison.
9. Build a reproducibility plan:
   - minimum implementation,
   - data needed,
   - baseline,
   - metric,
   - expected figure,
   - 3-day experiment.
10. Generate at least 3 possible paper ideas. Each idea must include:
    - title,
    - core hypothesis,
    - method sketch,
    - experiment,
    - likely venue.
11. Produce a group meeting slide version with 5 to 6 slides.

# style requirements

- Be precise and research-oriented.
- Separate facts from interpretation.
- If information is missing, write `Not specified in available text`.
- Do not overclaim novelty.
- Use concrete UAV examples instead of generic robotics language.
- Prefer tables for baselines, metrics, and paper ideas.
- Write in a style useful for ICRA/IROS/RA-L paper preparation.
- Keep equations in LaTeX when possible.
- End with actionable next steps.

# UAV-specific research focus

Always ask how the paper relates to:

- safe flight in cluttered environments,
- map quality under onboard sensing constraints,
- 3D reconstruction completeness and accuracy,
- LiDAR vs vision tradeoffs,
- obstacle avoidance under incomplete perception,
- forest-specific obstacles such as branches, trunks, vegetation, and occlusion,
- construction-site geometry, CAD/DXF comparison, and inspection targets,
- online planning and control feasibility,
- evaluation metrics that reviewers would trust.

# output template

````markdown
# Paper Note: [Title]

## 1. One-Sentence Summary

[One sentence.]

## 2. Research Problem

- Problem:
- Inputs:
- Outputs:
- Why this is a robotics problem:

## 3. Motivation and Gap

- Motivation:
- Gap:
- Why existing approaches are insufficient:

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

- Algorithm name:
- Inputs:
- Outputs:
- Main steps:

## 6. Experiments

| Experiment | Dataset/Platform | Purpose | Result |
|---|---|---|---|
| | | | |

## 7. Baselines and Metrics

| Baseline | Why included | Metric | Outcome |
|---|---|---|---|
| | | | |

## 8. Strengths

- 

## 9. Limitations

- 

## 10. Connection to My PhD Research

- UAV 3D reconstruction:
- Forest navigation:
- Obstacle avoidance/control:
- LiDAR/vision reconstruction:
- Construction inspection:
- Point cloud to CAD/DXF:

## 11. Reproducibility Plan

- Minimum reproducible experiment:
- Data:
- Code modules:
- Baselines:
- Metrics:
- Expected figure:
- 3-day plan:

## 12. Possible ICRA/IROS/RA-L Paper Ideas

| Idea | Hypothesis | Method | Experiment | Venue |
|---|---|---|---|---|
| | | | | |

## 13. Group Meeting Slide Version

### Slide 1: Paper Snapshot

### Slide 2: Problem and Gap

### Slide 3: Method

### Slide 4: Experiments

### Slide 5: Limitations

### Slide 6: My Research Direction
````
