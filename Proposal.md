# Smart Study Planner Agent

## Team

| Name | Roll Number | GitHub |
|---|---|---|
| Yahya Shahid | 058 | https://github.com/yahyashahid76 |
| Sameen Saqib | 098 | https://github.com/SameenSaqib |

## Idea

**One sentence:** Our Smart Study Planner Agent uses an AI language model through OpenRouter to analyse exam dates, subject difficulty, preparation progress and available study hours to generate personalized study plans.

**Who uses it and why:** Students with multiple subjects,
upcoming examinations and limited study time can use
this agent to decide what to study first and manage
their time effectively.

## Agent Design

**What it perceives:** Subject names, topics, exam dates, difficulty levels, preparation progress and available study hours entered by the student.

**How it decides:** 

The agent uses an AI language model through the OpenRouter API to make decisions. It sends the student's subjects, exam dates, difficulty levels, preparation progress and available study hours to the AI model.

The model analyses this information, determines which subjects require more attention and generates a personalized study timetable. Python is used to process the input and validate the generated timetable.

Whenever the student updates their preparation progress, the AI model generates an updated study plan.

**What it does:** It generates a prioritized study timetable, saves it in a CSV file and allows students to update and track their preparation progress.

### Diagram

```mermaid
flowchart TD
    A([Start]) --> B[Collect Student Information]
    B --> C[Process Input Data]
    C --> D[Send Data to OpenRouter API]
    D --> E[LLM Analyses Information]
    E --> F[AI Generates Study Plan]
    F --> G{Is Study Plan Valid?}
    G -->|No| H[Request Corrected Plan]
    H --> D
    G -->|Yes| I[Display and Save Plan]
    I --> J{Update Progress?}
    J -->|Yes| B
    J -->|No| K([End])
```



## Tools and Libraries

| Purpose | Tools and Libraries |
|---|---|
| Getting data | Python terminal input |
| Processing | Python, datetime and csv |
| Decision making | LLM through OpenRouter API |
| API communication | Requests |
| API key management | python-dotenv |
| Output | Terminal and CSV files |

**How to run it:**

```bash
pip install -r requirements.txt
Create a `.env` file using `.env.example` and add your OpenRouter API key.
python main.py
```

## Constraints Check

- [x] Designed to run as a local Python script.
- [x] No n8n, Zapier, Make or GitHub Actions.
- [ ] README.md and requirements.txt included.
- [ ] API key stored in `.env`, with `.gitignore` and `.env.example` included.
- [ ] Demonstration tested within 5 minutes.

## Plan

| Milestone | Goal | Owner |
|---|---|---|
| 1 | Create terminal menu and collect subject data | 058 |
| 2 | Integrate OpenRouter API for AI-based study planning | 098 |
| 3 | Generate timetable and track progress | Both |
| 4 | Testing, documentation and demonstration | Both |

## Risks

| Risk | Mitigation |
|---|---|
| Incorrect user input | Apply input validation |
| Incorrect AI-generated timetable | Validate the timetable and request a correction |
| API connection failure | Allow the user to retry |
| API usage limits | Limit unnecessary API requests |
| API key exposure | Store the API key in .env and exclude it using .gitignore |
| Missing CSV file | Create a new file when required |
| Limited development time | Complete basic features first |
