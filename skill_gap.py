
# -----------------------------------
# JOB ROLE REQUIRED SKILLS
# -----------------------------------

JOB_ROLES = {

    "Machine Learning Engineer": [
        "Python",
        "Machine Learning",
        "NumPy",
        "Pandas",
        "Scikit-learn",
        "SQL",
        "Statistics",
        "Matplotlib",
        "Deep Learning"
    ],

    "Data Scientist": [
        "Python",
        "Machine Learning",
        "Statistics",
        "NumPy",
        "Pandas",
        "SQL",
        "Matplotlib",
        "Scikit-learn",
        "Data Visualization"
    ],

    "Data Analyst": [
        "Python",
        "SQL",
        "Excel",
        "Power BI",
        "Pandas",
        "NumPy",
        "Statistics",
        "Data Visualization"
    ],

    "Python Developer": [
        "Python",
        "OOP",
        "Flask",
        "Django",
        "SQL",
        "REST API",
        "Git",
        "Data Structures"
    ],

    "Java Developer": [
        "Java",
        "OOP",
        "Data Structures",
        "Algorithms",
        "SQL",
        "JDBC",
        "Spring Boot",
        "Git"
    ],

    "Software Developer": [
        "Java",
        "Python",
        "Data Structures",
        "Algorithms",
        "OOP",
        "SQL",
        "Git",
        "Problem Solving"
    ],

    "Web Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Python",
        "Flask",
        "SQL",
        "Git"
    ],

    "AI Engineer": [
        "Python",
        "Artificial Intelligence",
        "Machine Learning",
        "Deep Learning",
        "NumPy",
        "Pandas",
        "TensorFlow",
        "PyTorch",
        "Scikit-learn"
    ]
}


# -----------------------------------
# SKILL GAP ANALYSIS FUNCTION
# -----------------------------------

def analyze_skill_gap(student_skills, target_role):

    required_skills = JOB_ROLES[target_role]

    # Convert student skills to lowercase
    student_skill_names = [
        skill.strip().lower()
        for skill in student_skills
    ]

    matched_skills = []
    missing_skills = []

    # Compare student skills with required skills
    for skill in required_skills:

        if skill.lower() in student_skill_names:

            matched_skills.append(skill)

        else:

            missing_skills.append(skill)

    return matched_skills, missing_skills


# -----------------------------------
# SKILL MATCH PERCENTAGE
# -----------------------------------

def calculate_skill_match(matched_skills, target_role):

    total_required = len(JOB_ROLES[target_role])

    if total_required == 0:
        return 0

    percentage = (
        len(matched_skills) / total_required
    ) * 100

    return round(percentage, 2)
