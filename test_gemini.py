
from gemini_evaluator import evaluate_with_gemini

result = evaluate_with_gemini(
    "What is Python?",
    "Python is a high-level programming language.",
    "Technical"
)

print(result)
