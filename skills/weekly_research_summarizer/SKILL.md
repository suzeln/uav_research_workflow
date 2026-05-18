# name

weekly_research_summarizer

# description

Summarize one week of paper reading, research ideas, experiments, and writing outputs. Prepare a concise research update and discussion questions for supervisor meeting with Prof. Cheng.

# when to use

Use this skill at the end of each week or before a group meeting when the user wants to summarize:

- papers read this week,
- main ideas learned,
- research gaps,
- experiments to try next,
- writing outputs,
- questions for Prof. Cheng.

# input format

```text
Week date range:
Paper notes:
Experiment notes:
Idea bank entries:
Writing outputs:
Questions or concerns:
```

Inputs may be pasted or provided as local paths.

# output format

Produce Markdown containing:

1. Papers read this week
2. Main ideas learned
3. Possible research gaps
4. Experiments to try next week
5. Writing outputs generated
6. Questions to discuss with supervisor Prof. Cheng

# step-by-step instructions

1. List papers read or partially read.
2. Summarize the main technical ideas in 3 to 6 bullets.
3. Extract research gaps connected to UAV robotics.
4. Identify experiments that can be done next week.
5. List writing outputs:
   - paper notes,
   - literature review paragraphs,
   - method drafts,
   - slides,
   - experiment plans.
6. Prepare questions for Prof. Cheng:
   - direction questions,
   - feasibility questions,
   - experiment design questions,
   - paper positioning questions.
7. End with a concrete plan for next week.

# style requirements

- Be concise enough for a meeting.
- Make progress visible.
- Separate completed work from planned work.
- Convert vague thoughts into specific questions.
- Do not hide uncertainty. Phrase uncertainty as research questions.
- Prefer bullet points and tables.

# UAV-specific research focus

Every weekly summary should connect back to at least two of:

- UAV 3D reconstruction,
- forest operation,
- obstacle avoidance and control,
- LiDAR/vision mapping,
- SLAM,
- active reconstruction,
- viewpoint planning,
- construction inspection,
- point cloud and CAD/DXF comparison.

# output template

```markdown
# Weekly Research Summary: [Date Range]

## 1. Papers Read This Week

| Paper | Topic | Status | Main Takeaway |
|---|---|---|---|
| | | | |

## 2. Main Ideas Learned

- 

## 3. Possible Research Gaps

- 

## 4. Experiments to Try Next Week

| Experiment | Why | Minimum Setup | Success Metric |
|---|---|---|---|
| | | | |

## 5. Writing Outputs Generated

- Paper notes:
- Literature review:
- Method draft:
- Slides:
- Experiment plans:

## 6. Questions for Prof. Cheng

1.
2.
3.

## 7. Plan for Next Week

- 
```

