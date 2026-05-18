# Paper Note: Voxblox: Incremental 3D Euclidean Signed Distance Fields for On-Board MAV Planning

## 1. One-Sentence Summary

Voxblox incrementally builds TSDF and ESDF maps from onboard depth sensing so a MAV can plan collision-free trajectories in unknown environments.

## 2. Research Problem

- Problem: Maintain a map representation that supports real-time obstacle avoidance and planning on a MAV.
- Inputs: Depth measurements, pose estimates, voxel map.
- Outputs: ESDF map with distance-to-obstacle queries.
- Why this is a robotics problem: The map must be updated online under limited compute while supporting safe flight.

## 3. Motivation and Gap

Many dense mapping methods represent surfaces but do not directly provide fast distance queries for motion planning. The gap is especially important for UAVs, because planning needs both geometric detail and quick safety checks.

## 4. Method Pipeline

1. Integrate depth observations into a TSDF voxel map.
2. Track updated surface voxels.
3. Propagate distance information to maintain an ESDF.
4. Query the ESDF during trajectory planning.

## 5. Key Equations / Algorithms

- TSDF integration fuses signed distance observations into voxel values.
- ESDF update propagates nearest-obstacle information through affected voxels.
- Planning queries distance and gradient values for collision avoidance.

## 6. Experiments

| Experiment | Dataset/Platform | Purpose | Result |
|---|---|---|---|
| Online mapping | MAV/depth setup | Show real-time map updates | Supports onboard planning |
| Map comparison | 3D environments | Compare map quality and runtime | Demonstrates practical ESDF updates |

## 7. Baselines and Metrics

| Baseline | Metric | Why it matters |
|---|---|---|
| Occupancy mapping | runtime, planning usefulness | Occupancy alone lacks smooth distance queries |
| Batch ESDF update | update time | Online UAV planning needs incremental updates |

## 8. Strengths

- Strong connection between mapping representation and planning.
- Practical for onboard MAV use.
- Useful foundation for obstacle avoidance and viewpoint planning.

## 9. Limitations

- Depends on reasonably accurate pose estimates.
- Does not solve high-level active reconstruction by itself.
- Thin obstacles and vegetation may require conservative sensing assumptions.

## 10. Connection to My PhD Research

- UAV 3D reconstruction: ESDF can support safe viewpoint selection during reconstruction.
- Forest UAV navigation: Distance fields can encode clearance around trunks and branches, but thin vegetation remains difficult.
- Obstacle avoidance and control: Provides the map query needed by local planners.
- Construction-site inspection: Can support safe flight around scaffolds, walls, and equipment.

## 11. Reproducibility Plan

- Minimum reproducible experiment: Build a synthetic voxel map and compare information-gain viewpoint selection with and without ESDF clearance.
- Required data: Synthetic forest or construction obstacle map.
- Required code modules: voxel grid, distance transform, candidate viewpoint sampler, metric computation.
- Baselines: information gain only, nearest frontier.
- Metrics: coverage, minimum clearance, path length, collision count.
- Visualization: 2D/3D map with trajectory and clearance heatmap.

## 12. Possible ICRA/IROS/RA-L Paper Ideas

| Idea | Hypothesis | Method sketch | Experiment | Venue |
|---|---|---|---|---|
| Safety-aware active reconstruction | Clearance-aware NBV improves safety with small coverage loss | Score views by information gain minus ESDF risk | Synthetic forest and construction scenes | RA-L/IROS |
| CAD-guided ESDF inspection | CAD targets improve inspection completeness | Combine CAD visibility and ESDF planning | Compare target coverage | ICRA |

## 13. Group Meeting Slide Version

- Slide 1: Voxblox builds planning-ready ESDF maps online.
- Slide 2: UAVs need distance queries, not only reconstructed surfaces.
- Slide 3: TSDF integration plus incremental ESDF update.
- Slide 4: Experiments show online mapping for MAV planning.
- Slide 5: Limitation is that active reconstruction is not addressed directly.
- Slide 6: My idea is to combine ESDF safety with reconstruction viewpoint planning.

