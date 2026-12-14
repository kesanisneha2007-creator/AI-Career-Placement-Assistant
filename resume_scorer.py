
def calculate_resume_score(resume_text, skills):

    score = 0

    # 1. Technical Skills (40 marks)
    skill_score = min(len(skills) / 8, 1) * 40

    # 2. Education (20 marks)
    education_keywords = [
        "education",
        "b.tech",
        "bachelor",
        "degree",
        "university",
        "college"
    ]

    education_score = 0

    for word in education_keywords:
        if word in resume_text.lower():
            education_score = 20
            break

    # 3. Projects (25 marks)
    project_keywords = [
        "projects",
        "project",
        "developed",
        "built",
        "implemented"
    ]

    project_score = 0

    for word in project_keywords:
        if word in resume_text.lower():
            project_score = 25
            break

    # 4. Experience (15 marks)
    experience_keywords = [
        "experience",
        "internship",
        "intern",
        "worked"
    ]

    experience_score = 0

    for word in experience_keywords:
        if word in resume_text.lower():
            experience_score = 15
            break

    # Calculate total score
    score = (
        skill_score
        + education_score
        + project_score
        + experience_score
    )

    # Return individual scores
    return {
        "Technical Skills": round(skill_score, 2),
        "Education": education_score,
        "Projects": project_score,
        "Experience": experience_score,
        "Total Score": round(score, 2)
    }
