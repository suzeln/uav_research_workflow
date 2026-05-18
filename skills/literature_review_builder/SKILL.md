# name

literature_review_builder

# description

Build related work paragraphs, taxonomy tables, comparison summaries, and research gap statements from a collection of paper notes. The output should support annual reports, thesis proposals, ICRA/IROS/RA-L papers, and CVPR-related reconstruction writing.

# when to use

Use this skill when the user asks to:

- write a literature review,
- synthesize multiple papers,
- build a taxonomy,
- compare methods,
- identify research gaps,
- prepare thesis proposal text,
- prepare related work for a paper.

# input format

```text
Target topic:
Target venue or document:
Paper notes:
Claim to support:
Preferred categories:
```

Paper notes may be pasted directly or provided as paths.

# output format

Produce Markdown containing:

1. Related work paragraphs
2. Taxonomy tables
3. Research gap paragraphs
4. Comparison between methods
5. Literature review for annual report and thesis proposal

# step-by-step instructions

1. Read all provided paper notes.
2. Group papers by technical role:
   - SLAM/mapping,
   - reconstruction,
   - active perception,
   - planning/control,
   - forest navigation,
   - construction inspection,
   - point cloud/CAD comparison.
3. Build a taxonomy table with method family, sensor, map, environment, metric, and limitation.
4. Write one related work paragraph per method family.
5. For each paragraph, end with a precise gap.
6. Compare methods using reviewer-relevant dimensions:
   - onboard feasibility,
   - environment complexity,
   - reconstruction accuracy,
   - safety,
   - runtime,
   - data requirements,
   - real robot validation.
7. Write a research gap paragraph that motivates the user's possible method.
8. Write a thesis proposal version in a broader, less narrow style.

# style requirements

- Do not list papers one by one without synthesis.
- Avoid exaggerated criticism.
- Use neutral academic language.
- Make the gap specific enough to motivate a method.
- Mention assumptions and evaluation limits.
- Use citations if BibTeX keys are provided.
- Make venue style explicit:
  - ICRA/IROS/RA-L: robot autonomy and experiments.
  - CVPR/3DV: reconstruction representation and metrics.
  - construction journals: inspection value and deployment.

# UAV-specific research focus

Prioritize comparison dimensions relevant to UAV research:

- onboard sensing and compute,
- flight safety,
- clutter and occlusion,
- forest vegetation,
- GPS-denied operation,
- dynamic feasibility,
- reconstruction completeness,
- CAD/DXF inspection value,
- active viewpoint planning,
- real-world deployment.

# output template

```markdown
# Literature Review: [Topic]

## 1. Taxonomy

| Family | Papers | Sensor | Representation | Planner/Method | Environment | Metrics | Limitation |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## 2. Related Work Paragraphs

### [Method Family 1]

[Paragraph.]

### [Method Family 2]

[Paragraph.]

## 3. Research Gap

[Gap paragraph.]

## 4. Method Comparison

| Method | Strength | Weakness | Relevance to My PhD |
|---|---|---|---|
| | | | |

## 5. Annual Report / Thesis Proposal Version

[Broader literature review text.]

## 6. Papers to Read Next

- 
```

