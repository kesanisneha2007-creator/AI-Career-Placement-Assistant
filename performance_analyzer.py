
import re


def extract_score(evaluation):
    if not evaluation:
        return None

    match = re.search(
        r"Score\s*:\s*(\d{1,3})\s*/\s*100",
        evaluation,
        re.IGNORECASE
    )

    if match:
        return min(int(match.group(1)), 100)

    return None


def clean_text(text):
    if not text:
        return ""

    text = str(text)
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"__(.*?)__", r"\1", text)
    text = text.replace("`", "")

    return text.strip()


def normalize_heading(text):
    text = clean_text(text)
    text = re.sub(r"^[#*\-\s]+", "", text)
    text = re.sub(r"^\d+[.)]\s*", "", text)
    text = text.rstrip(":").strip()

    return text.lower()


def extract_section(evaluation, section_name, next_sections):
    if not evaluation:
        return ""

    lines = clean_text(evaluation).splitlines()

    target = normalize_heading(section_name)
    stop_sections = {
        normalize_heading(name) for name in next_sections
    }

    collecting = False
    collected = []

    for line in lines:
        stripped = line.strip()

        if not stripped:
            if collecting:
                collected.append("")
            continue

        heading = normalize_heading(stripped)

        # Detect section headings
        if heading == target:
            collecting = True
            continue

        if collecting and heading in stop_sections:
            break

        if collecting:
            collected.append(stripped)

    return "\n".join(collected).strip()


def analyze_interview_performance(history):

    if not history:
        return {
            "total_attempts": 0,
            "average_score": 0,
            "highest_score": 0,
            "lowest_score": 0,
            "weak_areas": [],
            "recommendations": [],
            "trend": "No interview attempts available."
        }

    scored_attempts = []
    weak_areas = []
    recommendations = []

    for record in history:

        evaluation = record.get("evaluation", "")

        score = extract_score(evaluation)

        if score is None:
            continue

        scored_attempts.append({
            "score": score,
            "role": record.get("role", "Unknown"),
            "category": record.get("category", "Unknown"),
            "question": record.get("question", "")
        })

        missing = extract_section(
            evaluation,
            "Missing Points",
            [
                "Suggestions for Improvement",
                "A Better Sample Answer",
                "Feedback",
                "Correct Points",
                "Score"
            ]
        )

        suggestions = extract_section(
            evaluation,
            "Suggestions for Improvement",
            [
                "A Better Sample Answer",
                "Feedback",
                "Correct Points",
                "Missing Points",
                "Score"
            ]
        )

        if missing:
            weak_areas.append({
                "question": record.get("question", ""),
                "role": record.get("role", "Unknown"),
                "content": missing
            })

        if suggestions:
            recommendations.append({
                "question": record.get("question", ""),
                "role": record.get("role", "Unknown"),
                "content": suggestions
            })

    scores = [item["score"] for item in scored_attempts]

    if not scores:
        return {
            "total_attempts": 0,
            "average_score": 0,
            "highest_score": 0,
            "lowest_score": 0,
            "weak_areas": [],
            "recommendations": [],
            "trend": "No valid scores found."
        }

    average_score = sum(scores) / len(scores)

    if len(scores) >= 2:
        if scores[-1] > scores[-2]:
            trend = "Your latest score improved."
        elif scores[-1] < scores[-2]:
            trend = "Your latest score decreased."
        else:
            trend = "Your latest score remained the same."
    else:
        trend = "Complete more attempts to track your progress."

    return {
        "total_attempts": len(scored_attempts),
        "average_score": round(average_score, 2),
        "highest_score": max(scores),
        "lowest_score": min(scores),
        "weak_areas": weak_areas,
        "recommendations": recommendations,
        "trend": trend
    }
