import os
import csv
import json
import requests
from datetime import date, timedelta
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = os.getenv("OPENROUTER_MODEL", "openrouter/free")
URL = "https://openrouter.ai/api/v1/chat/completions"

subjects = []
fields = ["subject", "topics", "exam", "difficulty", "progress"]


def save_subjects():
    with open("subjects.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(subjects)


def load_subjects():
    if os.path.exists("subjects.csv"):
        with open("subjects.csv", encoding="utf-8") as file:
            subjects.extend(csv.DictReader(file))


def add_subject():
    print("\n--- Add Subject ---")

    name = input("Subject name: ").strip()
    topics = input("Topics: ").strip()
    exam = input("Exam date (YYYY-MM-DD): ")
    difficulty = input("Difficulty (Easy/Medium/Hard): ")
    progress = int(input("Preparation progress (0-100): "))

    if not name or not topics:
        print("Subject and topics cannot be empty.")
        return

    if date.fromisoformat(exam) < date.today():
        print("Exam date cannot be in the past.")
        return

    if difficulty.lower() not in ["easy", "medium", "hard"]:
        print("Invalid difficulty.")
        return

    if not 0 <= progress <= 100:
        print("Invalid progress.")
        return

    subjects.append({
        "subject": name,
        "topics": topics,
        "exam": exam,
        "difficulty": difficulty,
        "progress": progress
    })

    save_subjects()
    print("Subject added successfully!")


def view_subjects():
    print("\n--- Your Subjects ---")

    if not subjects:
        print("No subjects added.")
        return

    for i, s in enumerate(subjects, 1):
        print(f"\n{i}. {s['subject']}")
        print("Topics:", s["topics"])
        print("Exam:", s["exam"])
        print("Difficulty:", s["difficulty"])
        print("Progress:", str(s["progress"]) + "%")


def ask_ai(data, hours, correction=""):
    prompt = f"""
You are a Smart Study Planner Agent.

Today's date: {date.today()}
Available study hours: {hours}

Student information:
{json.dumps(data)}

Analyse exam urgency, difficulty, topics and preparation
progress. Decide which subjects should be studied first.

Generate a personalized study plan for today.
Do not exceed {hours} total study hours.
Only use the provided subjects and topics.
Do not schedule fully prepared subjects.

Return ONLY a JSON array in this format:

[
  {{
    "subject": "Subject name",
    "topic": "Topic to study",
    "hours": 1.5,
    "reason": "Reason for this priority"
  }}
]

{correction}
"""

    response = requests.post(
        URL,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": MODEL,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.3
        },
        timeout=60
    )

    response.raise_for_status()
    result = response.json()

    print("AI Model:", result.get("model", MODEL))

    text = result["choices"][0]["message"]["content"]

    start = text.find("[")
    end = text.rfind("]")

    if start == -1 or end == -1:
        raise ValueError("Invalid AI response.")

    return json.loads(text[start:end + 1])


def validate_plan(plan, hours, data):
    allowed = [s["subject"] for s in data]

    if not isinstance(plan, list) or not plan:
        return False

    total = 0

    try:
        for item in plan:
            duration = float(item["hours"])

            if item["subject"] not in allowed:
                return False

            if not 0 < duration <= hours:
                return False

            if not item["topic"] or not item["reason"]:
                return False

            total += duration

        return total <= hours + 0.000001

    except (KeyError, TypeError, ValueError):
        return False


def generate_plan():
    if not subjects:
        print("Add subjects first.")
        return

    if not API_KEY:
        print("OpenRouter API key is missing.")
        return

    hours = float(input("Available study hours today: "))

    if not 0 < hours <= 24:
        print("Enter valid study hours.")
        return

    data = []

    for s in subjects:
        remaining = (
            date.fromisoformat(s["exam"]) - date.today()
        ).days

        if int(s["progress"]) < 100 and remaining >= 0:
            item = s.copy()
            item["days_remaining"] = remaining
            data.append(item)

    if not data:
        print("No pending subjects with upcoming exams.")
        return

    print("\nAI is generating your study plan...")

    try:
        plan = ask_ai(data, hours)

        if not validate_plan(plan, hours, data):
            print("Requesting corrected plan...")
            plan = ask_ai(
                data, hours,
                "Previous plan was invalid. Follow all limits."
            )

        if not validate_plan(plan, hours, data):
            print("Invalid plan. Please try again.")
            return

        print("\n===== AI STUDY TIMETABLE =====")

        total = 0

        for i, item in enumerate(plan, 1):
            print(f"\nPriority {i}")
            print("Subject:", item["subject"])
            print("Topic:", item["topic"])
            print("Hours:", item["hours"])
            print("Reason:", item["reason"])

            total += float(item["hours"])

        print(f"\nTotal study hours: {total:g}")

        with open("study_plan.csv", "w",
                  newline="", encoding="utf-8") as file:

            writer = csv.DictWriter(
                file,
                fieldnames=["subject", "topic", "hours", "reason"],
                extrasaction="ignore"
            )

            writer.writeheader()
            writer.writerows(plan)

        print("Study plan saved to study_plan.csv")

    except requests.exceptions.HTTPError as e:
        print("API error:", e.response.status_code)
        print("Check API key, model or usage limit.")

    except requests.exceptions.RequestException:
        print("Connection failed. Check your internet.")

    except (ValueError, KeyError, IndexError, TypeError, AttributeError):
        print("Could not read the AI response. Try again.")


def update_progress():
    view_subjects()

    if not subjects:
        return

    number = int(input("\nSelect subject number: "))

    if not 1 <= number <= len(subjects):
        print("Invalid subject.")
        return

    progress = int(input("New progress (0-100): "))

    if not 0 <= progress <= 100:
        print("Invalid progress.")
        return

    subjects[number - 1]["progress"] = progress

    save_subjects()
    print("Progress updated successfully!")

    choice = input("Generate updated AI plan? (y/n): ")

    if choice.lower() == "y":
        generate_plan()


def view_plan():
    if not os.path.exists("study_plan.csv"):
        print("No saved study plan.")
        return

    print("\n--- Saved Study Plan ---")

    with open("study_plan.csv", encoding="utf-8") as file:
        for item in csv.DictReader(file):
            print("\nSubject:", item["subject"])
            print("Topic:", item["topic"])
            print("Hours:", item["hours"])
            print("Reason:", item["reason"])


def demo_data():
    today = date.today()

    subjects.clear()

    subjects.extend([
        {
            "subject": "Operating Systems",
            "topics": "Deadlock, Scheduling",
            "exam": str(today + timedelta(days=2)),
            "difficulty": "Hard",
            "progress": 30
        },
        {
            "subject": "Theory of Automata",
            "topics": "CFG, CNF, PDA",
            "exam": str(today + timedelta(days=4)),
            "difficulty": "Hard",
            "progress": 50
        },
        {
            "subject": "Artificial Intelligence",
            "topics": "BFS, DFS, A Star",
            "exam": str(today + timedelta(days=6)),
            "difficulty": "Medium",
            "progress": 70
        }
    ])

    save_subjects()
    print("Sample subjects loaded successfully!")


def main():
    load_subjects()

    while True:
        print("\n================================")
        print("    SMART STUDY PLANNER AGENT")
        print("       Powered by OpenRouter")
        print("================================")
        print("1. Add Subject")
        print("2. View Subjects")
        print("3. Generate AI Study Plan")
        print("4. Update Preparation Progress")
        print("5. View Saved Study Plan")
        print("6. Load Demo Data")
        print("7. Exit")

        choice = input("\nEnter choice: ")

        try:
            if choice == "1":
                add_subject()

            elif choice == "2":
                view_subjects()

            elif choice == "3":
                generate_plan()

            elif choice == "4":
                update_progress()

            elif choice == "5":
                view_plan()

            elif choice == "6":
                confirm = input("Replace current subjects? (y/n): ")
                if confirm.lower() == "y":
                    demo_data()

            elif choice == "7":
                print("Goodbye!")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Invalid input. Please try again.")


if __name__ == "__main__":
    main()
