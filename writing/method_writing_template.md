# Method Writing Template

## Method Section Title

Use a title that states the mechanism, not a vague label.

Example:

```text
Risk-Aware Viewpoint Planning for UAV Forest Reconstruction
```

## 1. Problem Formulation

We consider a UAV equipped with `[sensor]` operating in `[environment]`. At time `t`, the robot state is `[state]`, the current map is `[map]`, and the goal is to select `[action/viewpoint/trajectory]` that optimizes `[objective]` while satisfying `[constraints]`.

## 2. Notation Table

| Symbol | Meaning |
|---|---|
| `x_t` | UAV state at time `t` |
| `u_t` | Control input |
| `M_t` | Current map |
| `v` | Candidate viewpoint |
| `I(v; M_t)` | Information gain of viewpoint `v` |
| `C(v; M_t)` | Collision or clearance cost |
| `J(v)` | Total viewpoint objective |

## 3. Pipeline

1. Update map from sensor observations.
2. Generate candidate viewpoints or trajectories.
3. Score candidates using reconstruction utility and safety.
4. Select the best feasible candidate.
5. Execute trajectory with local replanning.
6. Repeat until coverage or inspection target is complete.

## 4. Equations

Example viewpoint objective:

```latex
\begin{equation}
J(v) = \lambda_I I(v; M_t) - \lambda_C C(v; M_t) - \lambda_L L(v, x_t),
\end{equation}
```

where `I(v; M_t)` is the expected reconstruction gain, `C(v; M_t)` penalizes low-clearance viewpoints, and `L(v, x_t)` is travel cost.

Example candidate selection:

```latex
\begin{equation}
v^\star = \arg\max_{v \in \mathcal{V}_t} J(v)
\quad \text{s.t.} \quad d(v, \mathcal{O}_t) \ge d_{\min}.
\end{equation}
```

## 5. Algorithm Block

```latex
\begin{algorithm}[t]
\caption{Risk-Aware UAV Viewpoint Planning}
\label{alg:risk_aware_viewpoint}
\begin{algorithmic}[1]
\STATE Initialize map $M_0$
\FOR{each planning step $t$}
    \STATE Update $M_t$ using the latest sensor observations
    \STATE Sample candidate viewpoints $\mathcal{V}_t$
    \FOR{each candidate $v \in \mathcal{V}_t$}
        \STATE Estimate reconstruction gain $I(v; M_t)$
        \STATE Estimate collision cost $C(v; M_t)$
        \STATE Compute objective $J(v)$
    \ENDFOR
    \STATE Select feasible viewpoint $v^\star$
    \STATE Plan and execute a trajectory toward $v^\star$
\ENDFOR
\end{algorithmic}
\end{algorithm}
```

## 6. ICRA/CVPR-Style Paragraph

Our method maintains an online map of the local environment and selects viewpoints that jointly improve reconstruction quality and flight safety. Unlike coverage-only exploration, the planner evaluates each candidate using both expected surface information gain and a clearance-aware risk term. This formulation is particularly important for UAV operation in cluttered scenes, where high-information viewpoints may be close to obstacles or dynamically infeasible. The selected viewpoint is passed to a local trajectory planner, allowing the system to replan as new observations reveal previously unseen geometry.

## 7. Adaptation Notes

- For forest reconstruction: add thin-obstacle uncertainty, vegetation semantics, and conservative clearance.
- For obstacle avoidance: emphasize ESDF distance, dynamic feasibility, and safety constraints.
- For construction inspection: replace generic information gain with CAD/DXF target visibility.
- For LiDAR mapping: model ray casting, voxel coverage, and scan matching stability.
- For vision-based reconstruction: model view angle, baseline, texture, and occlusion.

