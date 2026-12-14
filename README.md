# 🎯 AI-Powered Career & Placement Assistant

An AI-powered career guidance and placement preparation platform designed to help students analyze their resumes, identify skill gaps, discover job opportunities, and practice technical interviews.

## 🚀 Project Overview

The AI-Powered Career & Placement Assistant helps students prepare for their dream careers through resume analysis, personalized learning recommendations, job role suggestions, and AI-powered interview evaluation.

The application is developed using Python and Streamlit, with Google Gemini AI for intelligent interview feedback.

## ✨ Features

### 1. Resume Analysis
- Upload resumes in PDF format.
- Extract resume text.
- Identify technical skills.
- Generate a basic resume score.
- Display resume improvement feedback.

### 2. Skill Gap Analysis
- Select a target job role.
- Identify existing skills.
- Find missing skills.
- Calculate skill match percentage.

### 3. Personalized Learning Roadmap
- Generate learning topics based on missing skills.
- Provide structured learning guidance.
- Recommend free learning resources.

### 4. Job Role Recommendations
- Recommend suitable job roles.
- Calculate skill match percentages.
- Display matched and missing skills.

### 5. AI-Powered Interview Preparation
- Select an interview role.
- Practice Technical, Aptitude, and Coding questions.
- Submit answers for evaluation.
- Receive AI-generated scores and feedback using Google Gemini.

### 6. Interview History
- Save previous interview attempts.
- View questions, answers, and AI feedback.
- Track interview performance.

### 7. Performance Dashboard
- Display average, highest, and lowest scores.
- Visualize interview scores.
- Identify weak areas.
- Provide improvement recommendations.

### 8. Interview Report
- Download interview performance reports.
- Export interview history in CSV format.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Google Gemini AI | AI-powered interview evaluation |
| Pandas | Data processing |
| Altair | Data visualization |
| PyMuPDF | PDF text extraction |
| Regular Expressions | Skill extraction |
| JSON | Interview history storage |
| python-dotenv | Environment variable management |

## 📂 Project Structure

```text
AI_Career_Placement_Assistant/
│
├── app.py
├── resume_parser.py
├── skill_extractor.py
├── resume_scorer.py
├── skill_gap.py
├── learning_roadmap.py
├── learning_resources.py
├── job_recommender.py
├── interview_prep.py
├── gemini_evaluator.py
├── interview_history.py
├── performance_analyzer.py
├── answer_evaluator.py
│
├── .env
├── .gitignore
├── interview_history.json
│
└── README.md
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd AI_Career_Placement_Assistant
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install streamlit pandas altair pymupdf scikit-learn spacy google-genai python-dotenv
```

### Step 6: Configure Gemini API Key

Create a `.env` file in the project folder:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

Get an API key from Google AI Studio:

https://aistudio.google.com/

Never upload your API key to GitHub.

### Step 7: Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🎯 Project Objectives

- Help students improve their resumes.
- Identify skills required for different job roles.
- Provide personalized learning guidance.
- Improve technical interview preparation.
- Track interview performance over time.
- Support students in becoming placement-ready.

## 🔮 Future Enhancements

- Advanced ATS-style resume analysis.
- More job roles and interview question banks.
- Personalized AI career recommendations.
- User authentication and individual student profiles.
- Advanced interview performance analytics.
- Integration with job and internship platforms.

## 👩‍💻 Developed By

**B.Tech – Artificial Intelligence and Machine Learning Student**

This project is developed as a student mini project to explore Artificial Intelligence, Python development, and career preparation tools.

---

**Built with Python, Streamlit, and Google Gemini AI.**