# Idea Bank

This is the place for rough ideas. Do not make the threshold too high. Weak ideas can become useful after three more papers.

## Idea Template

### Idea: short title

- Source papers:
- Problem:
- Why it matters for UAV robotics:
- Core hypothesis:
- Possible method:
- Minimum experiment:
- Required data:
- Expected metric:
- Risk:
- Possible venue:
- Next action:

## Seed Ideas

### Risk-aware active reconstruction in forest environments

- Source papers: zhang_loam_2014, oleynikova_voxblox_2017
- Problem: UAVs need to reconstruct cluttered forest structure while avoiding thin obstacles and maintaining localization.
- Why it matters for UAV robotics: Forest flight combines perception uncertainty, collision risk, and incomplete reconstruction.
- Core hypothesis: A viewpoint planner that jointly scores reconstruction gain and local safety margin can improve coverage without increasing collision risk.
- Possible method: Use an ESDF map plus surface uncertainty to select viewpoints under dynamic feasibility constraints.
- Minimum experiment: Simulated forest with trunks and branches; compare frontier exploration against safety-aware next-best-view planning.
- Required data: Synthetic forest maps, simulated LiDAR or depth camera, UAV dynamics model.
- Expected metric: coverage, Chamfer distance, collision rate, path length, planning time.
- Risk: Thin branches may be hard to model and detect.
- Possible venue: ICRA, IROS, RA-L.
- Next action: Read active reconstruction and ESDF planning papers.

### Point cloud to CAD/DXF deviation inspection for UAV construction sites

- Source papers: add construction inspection papers
- Problem: UAV scans produce incomplete point clouds, but construction inspection requires reliable comparison against design drawings.
- Why it matters for UAV robotics: A useful UAV inspection system must connect autonomy to engineering decisions.
- Core hypothesis: Viewpoint planning guided by CAD/DXF elements can improve reconstruction of inspection-critical surfaces.
- Possible method: Parse CAD/DXF geometry, define inspection targets, plan UAV viewpoints for target visibility and safe flight.
- Minimum experiment: Compare unguided coverage path against CAD-targeted inspection path on a simple building frame.
- Required data: CAD/DXF model, point cloud, camera/LiDAR poses.
- Expected metric: target coverage, deviation accuracy, missed defect rate, flight time.
- Risk: CAD/DXF parsing may require simplifying assumptions.
- Possible venue: ICRA construction robotics, Automation in Construction, RA-L.
- Next action: Collect papers on scan-to-BIM and UAV inspection planning.

