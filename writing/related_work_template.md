# Related Work Template

## Section Goal

State what this related work section must prove.

Example:

```text
This section should show that existing UAV reconstruction and exploration methods do not jointly optimize reconstruction completeness, obstacle risk, and construction inspection targets.
```

## Subsection Structure

### UAV Mapping and SLAM

- What methods exist?
- What sensors and map representations are used?
- What environments are tested?
- What assumptions are made?
- Why are they insufficient for this paper?

### Active Reconstruction and Viewpoint Planning

- What utility functions are common?
- How is uncertainty measured?
- Are dynamics and obstacle risk included?
- Are experiments online or offline?

### Forest or Cluttered Environment Navigation

- What makes the environment hard?
- How are thin obstacles represented?
- What safety metrics are used?
- Are perception failures considered?

### Construction Inspection and CAD Comparison

- How are point clouds compared to CAD/BIM/DXF?
- What inspection targets are measured?
- How does robot planning affect inspection quality?

## Sentence Patterns

- `[Author] et al. propose [method] for [problem], showing [result]. However, the method assumes [assumption], which limits its use in [your setting].`
- `Several works address [topic], but they primarily optimize [metric] rather than [your target metric].`
- `In contrast, our work focuses on [specific UAV robotics gap].`

## Reviewer Expectation Checklist

- Include classic baselines.
- Include recent top-tier papers.
- Explain differences without exaggerating.
- Mention limitations precisely.
- End each paragraph with a gap that motivates your work.

