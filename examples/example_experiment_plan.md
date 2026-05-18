# Experiment Plan: ESDF-Aware Viewpoint Planning for UAV Reconstruction

## 1. Minimum Reproducible Experiment

- Core mechanism: Candidate viewpoints are scored by reconstruction gain and ESDF-based clearance.
- Simplified setup: 2D or small 3D synthetic forest map with trunks, branches, and unknown cells.
- Input: Occupancy grid, candidate viewpoints, start pose.
- Output: Selected viewpoint sequence and coverage map.
- Success criterion: Higher minimum clearance than information-gain-only planning while maintaining similar coverage.

## 2. Required Data

| Data | Source | Format | Required? |
|---|---|---|---|
| Synthetic forest map | Generated locally | CSV or NumPy later | Yes |
| Ground truth occupancy | Generated locally | CSV | Yes |
| Candidate viewpoints | Sampled locally | CSV | Yes |

## 3. Required Code Modules

- Data loader: read map grid.
- Environment/map: occupancy and distance field.
- Method: information gain minus clearance penalty.
- Baseline: information gain only.
- Metrics: coverage, collision rate, minimum clearance, path length.
- Visualization: map, trajectory, viewpoint scores.

## 4. Evaluation Metrics

- Primary metric: collision count or minimum clearance.
- Secondary metric 1: coverage percentage.
- Secondary metric 2: path length.
- Runtime metric: planning time per step.

## 5. Baselines

| Baseline | Description | Why fair |
|---|---|---|
| Information gain only | Selects viewpoint with highest unseen-cell gain | Common active reconstruction objective |
| Nearest frontier | Selects nearest frontier cell | Simple exploration baseline |

## 6. Visualization Plan

- Main result figure: selected trajectories over obstacle map.
- Failure case figure: information-gain-only viewpoint near obstacle.
- Debug visualization: ESDF heatmap with candidate scores.
- Group meeting figure: coverage vs minimum clearance scatter plot.

## 7. 3-Day Implementation Plan

### Day 1

- [ ] Generate synthetic forest maps.
- [ ] Implement occupancy grid and distance transform.
- [ ] Visualize map and candidate viewpoints.

### Day 2

- [ ] Implement information gain baseline.
- [ ] Add ESDF clearance penalty.
- [ ] Run first comparisons.

### Day 3

- [ ] Compute metrics.
- [ ] Make figures.
- [ ] Write a one-page result summary.

## 8. Risks and Simplifications

- Risk: A 2D grid may hide real 3D UAV constraints.
- Simplification: Start in 2D, then extend to 3D only if the trend is promising.
- Backup: If distance transform is difficult, use nearest obstacle distance from sampled obstacle points.

## Possible Future Paper Angle

- Hypothesis: Active reconstruction should optimize both information gain and flight safety in cluttered environments.
- Contribution: A risk-aware viewpoint planner for UAV forest reconstruction.
- Venue: RA-L with ICRA or IROS presentation option.

