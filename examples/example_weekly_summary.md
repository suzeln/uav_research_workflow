# Weekly Research Summary: Example Week

## 1. Papers Read This Week

| Paper | Topic | Status | Main Takeaway |
|---|---|---|---|
| zhang_loam_2014 | LiDAR SLAM | read | Separating fast odometry and slower mapping is a useful design pattern for UAV LiDAR reconstruction. |
| oleynikova_voxblox_2017 | Mapping for planning | read | ESDF maps connect dense geometry to obstacle avoidance and trajectory planning. |

## 2. Main Ideas Learned

- Mapping representation determines what a planner can ask in real time.
- UAV reconstruction papers should be evaluated not only by geometry quality but also by safety and feasibility.
- Forest environments need conservative handling of thin obstacles and incomplete observations.

## 3. Possible Research Gaps

- Many reconstruction methods do not include flight risk in viewpoint selection.
- Many obstacle avoidance methods do not evaluate reconstruction completeness.
- Construction inspection needs metrics that connect point cloud quality to CAD/DXF inspection targets.

## 4. Experiments to Try Next Week

| Experiment | Why | Minimum Setup | Success Metric |
|---|---|---|---|
| ESDF-aware viewpoint planning | Connect mapping for planning to active reconstruction | Synthetic forest grid | Coverage vs minimum clearance |
| CAD-guided viewpoint scoring | Connect inspection target to flight planning | Simple CAD-like box model | Target surface coverage |

## 5. Writing Outputs Generated

- Paper notes: 2 draft notes.
- Literature review: one paragraph on mapping for planning.
- Method draft: initial viewpoint objective.
- Slides: 6-slide group meeting outline.
- Experiment plans: one ESDF-aware active reconstruction plan.

## 6. Questions to Discuss with Prof. Cheng

1. Should I prioritize forest reconstruction or construction-site inspection for the first project?
2. What baseline would be most convincing for a risk-aware active reconstruction paper?
3. Is a simulation-first experiment acceptable before real UAV data?

## 7. Plan for Next Week

- Implement the ESDF-aware viewpoint planning toy experiment.
- Read 2 active reconstruction papers.
- Write one taxonomy table comparing mapping, planning, and reconstruction methods.

