# Experiment Candidates

Use this file to convert paper ideas into small testable experiments.

## Experiment Template

### Experiment: short title

- Source paper:
- Research question:
- Hypothesis:
- Minimum setup:
- Dataset or simulator:
- Method to implement:
- Baselines:
- Metrics:
- Visualization:
- 3-day plan:
- Expected result:
- Failure mode:
- Decision after experiment:

## Candidate 1: ESDF-based safety score for active reconstruction

- Source paper: oleynikova_voxblox_2017
- Research question: Does adding ESDF clearance to viewpoint scoring reduce collision risk during active reconstruction?
- Hypothesis: A safety-aware viewpoint score reduces near-collision events with a modest cost in path length.
- Minimum setup: 2D or 3D simulated clutter map with simple UAV kinematics.
- Dataset or simulator: Synthetic forest scene.
- Method to implement: Frontier or next-best-view planner with information gain plus clearance penalty.
- Baselines: Information gain only, shortest-path frontier exploration.
- Metrics: coverage, collision count, minimum clearance, path length, planning time.
- Visualization: Map, selected viewpoints, trajectory, clearance heatmap.
- 3-day plan: Day 1 scene and map; Day 2 planner; Day 3 metrics and plots.
- Expected result: Fewer unsafe viewpoints with similar coverage.
- Failure mode: Clearance penalty becomes too conservative.
- Decision after experiment: If promising, extend to 3D and real LiDAR datasets.

