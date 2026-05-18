# Experiments From Papers

This folder is for converting papers into small, reproducible experiments.

The goal is not to reproduce every detail of a paper. The goal is to extract one testable mechanism:

- a map representation,
- a planner,
- an evaluation metric,
- a loss function,
- a baseline comparison,
- a visualization,
- or a failure case.

## Workflow

1. Read the paper and fill `papers/notes/<paper_id>.md`.
2. Ask Codex to use `skills/paper_to_experiment/SKILL.md`.
3. Copy the output into a new experiment file:

```text
experiments_from_papers/<paper_id>_experiment_plan.md
```

4. Keep the experiment small enough for 3 days.
5. After implementing, record:
   - what worked,
   - what failed,
   - what to try next,
   - whether the idea belongs in `ideas/idea_bank.md`.

## Good Minimum Experiments

- Compare two viewpoint scoring functions on a synthetic scene.
- Test one planner in a simple forest-like obstacle field.
- Recompute a reconstruction metric from an existing point cloud.
- Evaluate point cloud to CAD distance on one simple object.
- Implement one equation or data structure from a paper.

## Bad Minimum Experiments

- Rebuild the entire paper system from scratch.
- Require a new real UAV dataset before any test can begin.
- Depend on undocumented code or paid services.
- Have no baseline.
- Have no metric.

