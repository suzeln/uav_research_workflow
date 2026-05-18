# Topic Map

Use this map to organize papers into research neighborhoods. A paper can belong to multiple topics.

## UAV 3D Reconstruction

Questions:

- How should a UAV select viewpoints to reduce reconstruction uncertainty?
- How do LiDAR, RGB, RGB-D, event cameras, and multi-camera rigs change reconstruction quality?
- How can reconstruction be evaluated against CAD/DXF or survey-grade scans?

Representative subtopics:

- Multi-view stereo
- Neural reconstruction
- Gaussian splatting and radiance fields
- LiDAR mapping
- Surface completion
- Active reconstruction
- Inspection path planning

## Forest UAV Navigation

Questions:

- How can a UAV perceive thin branches, trunks, shrubs, and partial occlusions?
- What map representation works under clutter, wind, changing lighting, and GPS-denied operation?
- How should navigation balance safety, coverage, and reconstruction quality?

Representative subtopics:

- Traversability estimation
- Thin obstacle detection
- LiDAR-inertial odometry
- Local replanning
- Perception-aware control
- Semantic mapping for vegetation

## Obstacle Avoidance and Control

Questions:

- What are the minimum sensing and compute requirements for safe flight?
- How can a planner remain safe when maps are incomplete?
- How can control handle aggressive maneuvers near obstacles?

Representative subtopics:

- ESDF/TSDF maps
- Safe corridor generation
- Model predictive control
- Sampling-based planning
- Trajectory optimization
- Chance-constrained planning

## SLAM and Mapping

Questions:

- Which SLAM assumptions fail in forest or construction environments?
- How do we quantify mapping drift when ground truth is sparse?
- How do dynamic objects affect inspection-quality reconstruction?

Representative subtopics:

- Visual-inertial odometry
- LiDAR-inertial odometry
- Loop closure
- Submap fusion
- Pose graph optimization
- Dense mapping

## Active Reconstruction and Viewpoint Planning

Questions:

- How can a UAV decide where to fly next for better reconstruction?
- What is the utility function: coverage, information gain, uncertainty, surface quality, or inspection value?
- How do we combine path feasibility and reconstruction quality?

Representative subtopics:

- Next-best view
- Frontier exploration
- Information gain
- Coverage planning
- Risk-aware planning
- Online replanning

## Construction Robotics and Inspection

Questions:

- How can reconstructed point clouds be compared with CAD/DXF models?
- What defects or deviations can be detected from UAV data?
- How can inspection results be reported to engineers?

Representative subtopics:

- Scan-to-BIM comparison
- As-built vs as-designed analysis
- Structural defect detection
- Progress monitoring
- Construction site navigation
- Safety-aware inspection planning

