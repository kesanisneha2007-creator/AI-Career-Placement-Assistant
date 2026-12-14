
import re


# Technical Skills Database

SKILLS = [
    # Programming Languages
    "Python",
    "Java",
    "C",
    "C++",
    "JavaScript",

    # AI and Machine Learning
    "Artificial Intelligence",
    "Machine Learning",
    "Deep Learning",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",

    # Data Science
    "NumPy",
    "Pandas",
    "Matplotlib",
    "Statistics",
    "Data Visualization",

    # Database
    "SQL",
    "MySQL",
    "PostgreSQL",
    "MongoDB",

    # Web Development
    "HTML",
    "CSS",
    "React",
    "Flask",
    "Django",
    "REST API",

    # Software Development
    "OOP",
    "Data Structures",
    "Algorithms",
    "Problem Solving",
    "Git",
    "JDBC",
    "Spring Boot",

    # Tools
    "Excel",
    "Power BI"
]


# Extract skills from resume text

def extract_skills(resume_text):

    found_skills = []

    text = resume_text.lower()

    for skill in SKILLS:

        pattern = (
            r"(?<!\w)"
            + re.escape(skill.lower())
            + r"(?!\w)"
        )

        if re.search(pattern, text):

            found_skills.append(skill)

    return found_skills
