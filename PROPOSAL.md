# Smart Study Planner Agent

## Team

| Name | Roll Number | GitHub |
|---|---|---|
| Yahya Shahid | 058 | https://github.com/yahyashahid76 |
| Sameen Saqib | 098 | https://github.com/SameenSaqib |

## Idea

**One sentence:** Our Smart Study Planner Agent helps students organize their studies by analysing exam dates, subject difficulty and preparation progress to generate a prioritized study timetable.

**Who uses it and why:** Students who have multiple subjects, upcoming examinations and limited study time can use this agent to decide what to study first and manage their time effectively.

## Agent Design

**What it perceives:** Subject names, topics, exam dates, difficulty levels, preparation progress and available study hours entered by the student.

**How it decides:** The agent calculates the remaining days until each exam, checks topic difficulty and preparation progress, calculates priority scores and distributes available study hours accordingly.

**What it does:** It generates a prioritized study timetable, saves it in a CSV file and allows students to update and track their preparation progress.

### Diagram

```mermaid
flowchart TD
    A([Start]) --> B[Enter Subjects and Topics]
    B --> C[Enter Exam Dates and Difficulty]
    C --> D[Enter Preparation Progress]
    D --> E[Enter Available Study Hours]
    E --> F[Calculate Days Remaining]
    F --> G[Calculate Priority Scores]
    G --> H[Rank Incomplete Topics]
    H --> I[Allocate Study Hours]
    I --> J[Generate Study Timetable]
    J --> K[Save and Display Study Plan]
    K --> L{Update Progress?}
    L -->|Yes| M[Update Completed Topics]
    M --> F
    L -->|No| N([End])
```

## Tools and Libraries

| Purpose | Tools and Libraries |
|---|---|
| Getting data | Python terminal input |
| Processing | Python and datetime |
| Decision making | Rule-based logic and calculations |
| Output | Terminal and CSV files |

**How to run it:**

```bash
pip install -r requirements.txt
python main.py
```

## Constraints Check

- [x] Designed to run as a local Python script.
- [x] No n8n, Zapier, Make or GitHub Actions.
- [ ] README.md and requirements.txt included.
- [x] No API keys required.
- [ ] Demonstration tested within 5 minutes.

## Plan

| Milestone | Goal | Owner |
|---|---|---|
| 1 | Create terminal menu and collect subject data | 058 |
| 2 | Calculate priority scores | 098 |
| 3 | Generate timetable and track progress | Both |
| 4 | Testing, documentation and demonstration | Both |

## Risks

| Risk | Mitigation |
|---|---|
| Incorrect user input | Apply input validation |
| Incorrect priority calculation | Test different study scenarios |
| Missing CSV file | Create a new file when required |
| Insufficient study time | Allocate hours according to priority |
| Limited development time | Complete basic features first |
