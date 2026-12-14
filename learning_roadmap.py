
LEARNING_RESOURCES = {
    "Machine Learning": [
        "Understand supervised and unsupervised learning",
        "Learn regression and classification",
        "Practice model training and testing",
        "Build a simple ML project"
    ],

    "Scikit-learn": [
        "Learn Scikit-learn basics",
        "Practice train_test_split()",
        "Learn LinearRegression and DecisionTree",
        "Evaluate models using accuracy and MSE"
    ],

    "SQL": [
        "Learn SELECT, WHERE and ORDER BY",
        "Practice GROUP BY and aggregate functions",
        "Learn JOIN operations",
        "Solve SQL practice questions"
    ],

    "Statistics": [
        "Learn Mean, Median and Mode",
        "Understand Probability",
        "Learn Variance and Standard Deviation",
        "Study Probability Distributions"
    ],

    "Excel": [
        "Learn Excel formulas",
        "Practice sorting and filtering",
        "Learn Pivot Tables",
        "Create a simple dashboard"
    ],

    "Power BI": [
        "Learn Power BI interface",
        "Import and clean datasets",
        "Learn basic DAX",
        "Create interactive dashboards"
    ],

    "Git": [
        "Learn Git basics",
        "Practice add, commit and push",
        "Learn GitHub repositories",
        "Upload a project to GitHub"
    ],

    "REST API": [
        "Understand HTTP methods",
        "Learn GET and POST requests",
        "Practice API testing",
        "Build a simple REST API"
    ],

    "Flask": [
        "Learn Flask basics",
        "Understand routes",
        "Connect Flask with a database",
        "Build a small web application"
    ],

    "Django": [
        "Learn Django project structure",
        "Understand models and views",
        "Learn URL routing",
        "Build a Django application"
    ]
}


def generate_learning_roadmap(missing_skills):

    roadmap = {}

    for skill in missing_skills:

        if skill in LEARNING_RESOURCES:
            roadmap[skill] = LEARNING_RESOURCES[skill]

    return roadmap
