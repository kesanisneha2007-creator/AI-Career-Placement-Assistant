
from skill_gap import JOB_ROLES


# -----------------------------------
# JOB ROLE RECOMMENDATION
# -----------------------------------

def recommend_job_roles(student_skills):

    recommendations = []

    # Convert student skills to lowercase
    student_skills = [
        skill.strip().lower()
        for skill in student_skills
    ]

    # Compare skills with every job role
    for role, required_skills in JOB_ROLES.items():

        matched_skills = []
        missing_skills = []

        for skill in required_skills:

            if skill.lower() in student_skills:
                matched_skills.append(skill)
            else:
                missing_skills.append(skill)

        # Calculate match percentage
        total_skills = len(required_skills)

        if total_skills > 0:

            match_percentage = (
                len(matched_skills) / total_skills
            ) * 100

        else:
            match_percentage = 0

        recommendations.append({

            "role": role,

            "match_percentage": round(
                match_percentage, 2
            ),

            "matched_skills": matched_skills,

            "missing_skills": missing_skills

        })

    # Sort roles from highest match to lowest
    recommendations.sort(
        key=lambda x: x["match_percentage"],
        reverse=True
    )

    return recommendations
