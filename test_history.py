
from interview_history import (
    save_interview_history,
    load_interview_history
)

# =====================================
# TEST INTERVIEW HISTORY SAVING
# =====================================

print("Testing Interview History...")

# Sample interview evaluation
role = "Python Developer"

category = "Technical"

question = "What is Python?"

answer = "Python is a high-level programming language."

evaluation = """
Score: 40/100

Feedback:
Good attempt! Your answer is correct but needs more explanation.

Missing points:
1. Interpreted language
2. Dynamically typed
3. Simple syntax
4. Applications of Python
"""


# =====================================
# SAVE INTERVIEW RECORD
# =====================================

try:

    result = save_interview_history(
        role=role,
        category=category,
        question=question,
        answer=answer,
        evaluation=evaluation
    )

    if result:

        print("\nInterview record saved successfully!")

except Exception as e:

    print("\nError while saving:", e)


# =====================================
# LOAD INTERVIEW HISTORY
# =====================================

try:

    history = load_interview_history()

    print("\nTotal Interview Records:", len(history))

    print("\nSaved Interview Records:")

    for index, record in enumerate(history, start=1):

        print("\n-----------------------------")

        print("Interview:", index)

        print("Date:", record["date"])

        print("Role:", record["role"])

        print("Category:", record["category"])

        print("Question:", record["question"])

        print("Answer:", record["answer"])

        print("Evaluation:", record["evaluation"])

        print("-----------------------------")


except Exception as e:

    print("\nError while loading:", e)


# =====================================
# FINAL RESULT
# =====================================

if history:

    print("\nSUCCESS: Interview history is working!")

else:

    print("\nFAILED: No interview records found.")
