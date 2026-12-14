
from interview_history import load_interview_history
from performance_analyzer import analyze_interview_performance

history = load_interview_history()

print("Total records:", len(history))

for i, record in enumerate(history, start=1):
    print("\n========== ATTEMPT", i, "==========")
    print("Question:", record.get("question"))

    evaluation = record.get("evaluation", "")
    print("\nActual Gemini Evaluation:")
    print(evaluation)

    print("\n----------------------------")

analysis = analyze_interview_performance(history)

print("\n========== ANALYSIS ==========")
print("Total Attempts:", analysis["total_attempts"])

print("\nWEAK AREAS:")
for item in analysis["weak_areas"]:
    print(item)

print("\nRECOMMENDATIONS:")
for item in analysis["recommendations"]:
    print(item)
