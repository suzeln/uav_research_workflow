# name

paper_to_latex_method

# description

Convert a paper method, algorithm, or reading note into a LaTeX-ready method draft for robotics or reconstruction writing. The output should help create an ICRA/IROS/RA-L/CVPR-style method section.

# when to use

Use this skill when the user asks to:

- write a method section,
- turn a paper into LaTeX equations,
- extract notation and algorithms,
- adapt an existing method to UAV forest reconstruction,
- adapt a planner to obstacle avoidance,
- prepare a method draft for a future paper.

# input format

```text
Paper title:
Method summary:
Important equations:
Algorithm description:
Target adaptation:
Target venue:
```

If equations are not available, create symbolic placeholders and mark them as draft notation.

# output format

Produce Markdown containing:

1. Problem formulation
2. Notation table
3. Method pipeline
4. LaTeX equations
5. Algorithm block
6. CVPR/ICRA-style method paragraphs
7. How to adapt the method to UAV forest reconstruction or obstacle avoidance

# step-by-step instructions

1. Define the robot state, sensor observations, map, decision variables, and objective.
2. Create a notation table with symbols and meanings.
3. Write a pipeline from observation to action or reconstruction.
4. Convert the key method into LaTeX equations.
5. Write an algorithm block using `algorithm` and `algorithmic` style.
6. Write 2 to 4 method paragraphs:
   - overview,
   - core formulation,
   - implementation details,
   - adaptation or deployment.
7. Add a subsection explaining adaptation to:
   - UAV forest reconstruction,
   - obstacle avoidance,
   - construction inspection,
   - or point cloud/CAD comparison.
8. Highlight assumptions that must be changed for real UAV deployment.

# style requirements

- Use clean, standard notation.
- Do not invent unsupported claims.
- Mark uncertain equations as `Draft`.
- Use concise academic prose.
- Make paragraphs suitable for robotics paper writing.
- Prefer `argmax`, `argmin`, constraints, map update equations, and cost functions when relevant.
- Avoid vague phrases such as `we use AI` or `the system is smart`.

# UAV-specific research focus

Include UAV-specific variables when relevant:

- state `x_t`,
- control `u_t`,
- pose `T_t`,
- map `M_t`,
- candidate viewpoint `v`,
- trajectory `\tau`,
- obstacle set `\mathcal{O}`,
- sensor observation `z_t`,
- information gain `I`,
- clearance or risk cost `C`,
- reconstruction uncertainty `U`.

# output template

````markdown
# LaTeX Method Draft: [Method Name]

## 1. Problem Formulation

[Academic paragraph.]

## 2. Notation Table

| Symbol | Meaning |
|---|---|
| | |

## 3. Method Pipeline

1.
2.
3.

## 4. LaTeX Equations

```latex
\begin{equation}

\end{equation}
```

## 5. Algorithm Block

```latex
\begin{algorithm}[t]
\caption{Method Name}
\begin{algorithmic}[1]
\STATE ...
\end{algorithmic}
\end{algorithm}
```

## 6. CVPR/ICRA-Style Method Paragraphs

### Overview

### Core Formulation

### Implementation Details

## 7. Adaptation to UAV Forest Reconstruction or Obstacle Avoidance

- Required change:
- New variable:
- New constraint:
- New experiment:
````
