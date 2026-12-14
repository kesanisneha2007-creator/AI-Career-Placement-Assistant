
import json
import os
from datetime import datetime

HISTORY_FILE = "interview_history.json"


def load_interview_history():

    if not os.path.exists(HISTORY_FILE):
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return []


def save_interview_history(
    role,
    category,
    question,
    answer,
    evaluation
):

    history = load_interview_history()

    new_record = {
        "date": datetime.now().strftime("%d-%m-%Y %I:%M %p"),
        "role": role,
        "category": category,
        "question": question,
        "answer": answer,
        "evaluation": evaluation
    }

    history.append(new_record)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(
            history,
            file,
            indent=4,
            ensure_ascii=False
        )

    return True


def clear_interview_history():

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump([], file, indent=4)

    return True
