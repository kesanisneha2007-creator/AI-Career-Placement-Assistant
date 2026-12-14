
# ---------------------------------------
# INTERVIEW ANSWER EVALUATOR
# ---------------------------------------

def evaluate_answer(answer, category):

    answer = answer.strip()

    # Empty answer check
    if not answer:

        return {
            "score": 0,
            "feedback": "Please write an answer.",
            "suggestions": [
                "Read the question carefully.",
                "Write your answer in your own words."
            ]
        }

    words = answer.split()
    word_count = len(words)

    score = 0
    suggestions = []

    # --------------------------------
    # ANSWER LENGTH CHECK
    # --------------------------------

    if word_count >= 40:
        score += 40

    elif word_count >= 20:
        score += 30
        suggestions.append(
            "Add more explanation to your answer."
        )

    elif word_count >= 10:
        score += 20
        suggestions.append(
            "Your answer is short. Explain the concept."
        )

    else:
        score += 10
        suggestions.append(
            "Write a more detailed answer."
        )

    # --------------------------------
    # EXPLANATION CHECK
    # --------------------------------

    explanation_words = [
        "because",
        "therefore",
        "example",
        "for example",
        "such as",
        "difference",
        "process",
        "used",
        "means"
    ]

    found_explanations = [
        word for word in explanation_words
        if word in answer.lower()
    ]

    if found_explanations:
        score += 30
    else:
        suggestions.append(
            "Include an explanation or example."
        )

    # --------------------------------
    # ANSWER STRUCTURE CHECK
    # --------------------------------

    if word_count >= 20 and "." in answer:
        score += 30
    else:
        suggestions.append(
            "Organize your answer into clear sentences."
        )

    # --------------------------------
    # FINAL FEEDBACK
    # --------------------------------

    if score >= 80:
        feedback = "Good answer! Keep practicing."

    elif score >= 60:
        feedback = "Good attempt. Some improvements are needed."

    elif score >= 40:
        feedback = "Your answer needs more explanation."

    else:
        feedback = "Try again with a more detailed answer."

    return {
        "score": score,
        "feedback": feedback,
        "suggestions": suggestions,
        "word_count": word_count
    }
