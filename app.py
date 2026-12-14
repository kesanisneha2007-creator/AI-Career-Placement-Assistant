
import streamlit as st
import re
import pandas as pd
import altair as alt

from resume_parser import extract_resume_text
from skill_extractor import extract_skills
from resume_scorer import calculate_resume_score

from skill_gap import (
    JOB_ROLES,
    analyze_skill_gap,
    calculate_skill_match
)

from learning_roadmap import generate_learning_roadmap
from learning_resources import get_learning_resources
from job_recommender import recommend_job_roles

from interview_prep import (
    INTERVIEW_QUESTIONS,
    get_interview_questions
)

from gemini_evaluator import evaluate_with_gemini

from interview_history import (
    load_interview_history,
    save_interview_history,
    clear_interview_history
)

from performance_analyzer import analyze_interview_performance


# =====================================
# HELPER FUNCTIONS
# =====================================

def extract_score(evaluation):

    if not evaluation:
        return None

    match = re.search(
        r"Score(?:\s+out\s+of\s+100)?\s*:\s*(\d{1,3})\s*/\s*100",
        evaluation,
        re.IGNORECASE
    )

    if match:
        return min(int(match.group(1)), 100)

    return None


def clean_evaluation_text(text):

    if not text:
        return ""

    return str(text).replace("**", "").strip()


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="AI Career & Placement Assistant",
    page_icon="🎯",
    layout="wide"
)


# =====================================
# MAIN TITLE
# =====================================

st.title("🎯 AI-Powered Career & Placement Assistant")

st.write(
    "Your personal assistant for resume analysis, "
    "skill development and placement preparation."
)

st.divider()


# =====================================
# STUDENT DETAILS
# =====================================

st.header("👩‍🎓 Student Details")

col1, col2 = st.columns(2)

with col1:

    name = st.text_input(
        "Enter your name",
        key="student_name_input"
    )

with col2:

    branch = st.selectbox(
        "Select your branch",
        ["AIML", "CSE", "ECE", "EEE", "Other"],
        key="student_branch_input"
    )


if st.button("Submit Student Details"):

    if name.strip():

        st.session_state["student_name"] = name
        st.session_state["student_branch"] = branch

        st.success(f"Welcome {name}!")

    else:

        st.warning("Please enter your name.")


st.divider()


# =====================================
# RESUME UPLOAD
# =====================================

st.header("📄 Resume Analysis")

uploaded_file = st.file_uploader(
    "Upload your resume (PDF)",
    type=["pdf"],
    key="resume_upload"
)


if uploaded_file is not None:

    st.success("Resume uploaded successfully!")

    if st.button("Analyze My Resume"):

        try:

            resume_text = extract_resume_text(uploaded_file)

            if resume_text.strip():

                skills = extract_skills(resume_text)

                score_details = calculate_resume_score(
                    resume_text,
                    skills
                )

                st.session_state["resume_text"] = resume_text
                st.session_state["resume_skills"] = skills
                st.session_state["score_details"] = score_details

                for key in [
                    "matched_skills",
                    "missing_skills",
                    "skill_percentage",
                    "analyzed_role"
                ]:

                    st.session_state.pop(key, None)

                st.success(
                    "Resume analysis completed successfully!"
                )

            else:

                st.warning(
                    "No readable text found in this PDF."
                )

        except Exception as e:

            st.error(f"Resume analysis failed: {e}")


# =====================================
# DISPLAY RESUME RESULTS
# =====================================

if "resume_skills" in st.session_state:

    resume_text = st.session_state["resume_text"]
    skills = st.session_state["resume_skills"]
    score_details = st.session_state["score_details"]

    st.divider()

    st.subheader("📃 Extracted Resume Content")

    st.text_area(
        "Resume Text",
        resume_text,
        height=250
    )

    st.subheader("💻 Technical Skills Identified")

    if skills:

        st.success(f"Found {len(skills)} technical skills!")

        st.write(", ".join(skills))

    else:

        st.warning("No technical skills found.")

    # RESUME SCORE

    st.divider()

    st.header("📊 Resume Score Analysis")

    total_score = score_details["Total Score"]

    st.metric(
        "Overall Resume Score",
        f"{total_score}/100"
    )

    st.progress(
        max(0, min(int(total_score), 100)) / 100
    )

    st.subheader("Score Breakdown")

    col1, col2 = st.columns(2)

    score_items = [
        (key, value)
        for key, value in score_details.items()
        if key != "Total Score"
    ]

    for index, (category_name, marks) in enumerate(score_items):

        with [col1, col2][index % 2]:

            st.write(f"**{category_name}**")
            st.write(f"{marks} marks")

    st.subheader("💡 Resume Feedback")

    if total_score >= 80:

        st.success("Good resume! Keep improving your skills.")

    elif total_score >= 50:

        st.info("Good start! Improve your resume further.")

    else:

        st.warning(
            "Add more relevant skills, projects and education details."
        )

    st.caption(
        "This is a basic rule-based score, not an official ATS score."
    )

    # SKILL GAP ANALYSIS

    st.divider()

    st.header("🎯 Skill Gap Analysis")

    target_role = st.selectbox(
        "Select your Target Job Role",
        list(JOB_ROLES.keys()),
        key="target_job_role"
    )

    if st.button("Analyze Skill Gap"):

        matched, missing = analyze_skill_gap(
            skills,
            target_role
        )

        percentage = calculate_skill_match(
            matched,
            target_role
        )

        st.session_state["matched_skills"] = matched
        st.session_state["missing_skills"] = missing
        st.session_state["skill_percentage"] = percentage
        st.session_state["analyzed_role"] = target_role

    if "missing_skills" in st.session_state:

        matched = st.session_state["matched_skills"]
        missing = st.session_state["missing_skills"]
        percentage = st.session_state["skill_percentage"]
        selected_role = st.session_state["analyzed_role"]

        st.subheader(f"Results for {selected_role}")

        st.subheader("✅ Your Existing Skills")

        if matched:
            st.success(", ".join(matched))
        else:
            st.info("No matching skills found.")

        st.subheader("📚 Skills You Need to Learn")

        if missing:
            st.warning(", ".join(missing))
        else:
            st.success("All required skills matched!")

        st.subheader("📈 Skill Match Percentage")

        st.metric("Your Skill Match", f"{percentage}%")

        st.progress(
            max(0, min(percentage, 100)) / 100
        )

        # LEARNING ROADMAP

        st.divider()

        st.header("🗺️ Personalized Learning Roadmap")

        roadmap = generate_learning_roadmap(missing)

        if roadmap:

            for skill, topics in roadmap.items():

                with st.expander(f"📚 Learn {skill}"):

                    for index, topic in enumerate(topics, start=1):

                        st.write(f"{index}. {topic}")

        elif missing:

            st.info("Learning roadmap is not available yet.")

        else:

            st.success("You have all the required skills!")

        # FREE RESOURCES

        st.divider()

        st.header("🎓 Free Learning Resources")

        resources = get_learning_resources(missing)

        if resources:

            for skill, resource_list in resources.items():

                with st.expander(f"🌐 Resources for {skill}"):

                    for resource in resource_list:

                        st.markdown(
                            f"**[{resource['name']}]"
                            f"({resource['url']})**"
                        )

                        st.write(resource["description"])

                        st.divider()

        elif missing:

            st.info("Resources for these skills will be added soon.")

        else:

            st.success("No missing skills!")

    # JOB ROLE RECOMMENDATIONS

    st.divider()

    st.header("💼 Recommended Job Roles")

    recommendations = recommend_job_roles(skills)

    if recommendations:

        for index, item in enumerate(recommendations[:3], start=1):

            with st.expander(
                f"{index}. {item['role']} - {item['match_percentage']}%",
                expanded=(index == 1)
            ):

                st.metric(
                    "Skill Match",
                    f"{item['match_percentage']}%"
                )

                st.progress(
                    max(0, min(item["match_percentage"], 100)) / 100
                )

                st.write("**Matching Skills:**")

                st.write(
                    ", ".join(item["matched_skills"])
                    if item["matched_skills"]
                    else "None"
                )

                st.write("**Skills to Improve:**")

                st.write(
                    ", ".join(item["missing_skills"])
                    if item["missing_skills"]
                    else "All required skills matched!"
                )

    else:

        st.info("No job recommendations available.")


# =====================================
# GEMINI AI INTERVIEW PREPARATION
# =====================================

st.divider()

st.header("🎤 AI-Powered Interview Preparation")

st.write(
    "Practice interview questions and get intelligent "
    "feedback using Google Gemini AI."
)

interview_role = st.selectbox(
    "Select your Interview Role",
    list(INTERVIEW_QUESTIONS.keys()),
    key="interview_role"
)

category = st.selectbox(
    "Select Question Category",
    ["Technical", "Aptitude", "Coding"],
    key="interview_category"
)

questions = get_interview_questions(
    interview_role,
    category
)


if questions:

    selected_question = st.selectbox(
        "Choose an Interview Question",
        questions,
        key="selected_interview_question"
    )

    st.info(selected_question)

    answer = st.text_area(
        "✍️ Write Your Answer",
        placeholder="Write your answer here...",
        height=180,
        key="interview_answer"
    )

    if st.button("🤖 Evaluate with Gemini AI"):

        if answer.strip():

            with st.spinner("Gemini AI is evaluating your answer..."):

                try:

                    result = evaluate_with_gemini(
                        selected_question,
                        answer,
                        category
                    )

                    if not result or not result.strip():

                        raise ValueError(
                            "Gemini returned an empty evaluation."
                        )

                    save_interview_history(
                        role=interview_role,
                        category=category,
                        question=selected_question,
                        answer=answer,
                        evaluation=result
                    )

                    st.session_state["gemini_result"] = result
                    st.session_state["gemini_question"] = selected_question
                    st.session_state["gemini_role"] = interview_role
                    st.session_state["gemini_category"] = category
                    st.session_state["gemini_answer"] = answer

                    st.success(
                        "Evaluation completed and saved successfully!"
                    )

                except Exception as e:

                    st.error(f"Evaluation failed: {e}")

        else:

            st.warning("Please write your answer first.")

    # DISPLAY GEMINI EVALUATION

    if (
        st.session_state.get("gemini_question") == selected_question
        and st.session_state.get("gemini_role") == interview_role
        and st.session_state.get("gemini_category") == category
        and "gemini_result" in st.session_state
    ):

        st.divider()

        st.subheader("📊 Gemini AI Evaluation")

        st.markdown(
            clean_evaluation_text(
                st.session_state["gemini_result"]
            )
        )

else:

    st.warning("No questions available for this category.")


# =====================================
# INTERVIEW HISTORY
# =====================================

st.divider()

st.header("📚 Interview Practice History")

history = load_interview_history()

if history:

    st.success(f"Total interview attempts: {len(history)}")

    scored_records = []

    for record in history:

        score = extract_score(
            record.get("evaluation", "")
        )

        if score is not None:

            scored_records.append({
                "Date": record.get("date", ""),
                "Role": record.get("role", ""),
                "Category": record.get("category", ""),
                "Score": score
            })

    if scored_records:

        scores = [
            record["Score"]
            for record in scored_records
        ]

        average_score = sum(scores) / len(scores)

        col1, col2, col3 = st.columns(3)

        col1.metric("Average Score", f"{average_score:.1f}/100")
        col2.metric("Highest Score", f"{max(scores)}/100")
        col3.metric("Lowest Score", f"{min(scores)}/100")

        # PERFORMANCE DASHBOARD

        st.subheader("📈 Performance Dashboard")

        chart_data = pd.DataFrame({
            "Attempt": [
                f"Attempt {i}"
                for i in range(1, len(scores) + 1)
            ],
            "Score": scores
        })

        chart = alt.Chart(chart_data).mark_bar().encode(
            x=alt.X("Attempt:N", title="Interview Attempts"),
            y=alt.Y(
                "Score:Q",
                title="Score out of 100",
                scale=alt.Scale(domain=[0, 100], nice=False),
                axis=alt.Axis(values=[0, 20, 40, 60, 80, 100])
            ),
            tooltip=[
                alt.Tooltip("Attempt:N"),
                alt.Tooltip("Score:Q")
            ]
        ).properties(height=350)

        st.altair_chart(chart, width="stretch")

        # SCORE TABLE

        st.subheader("📋 Score Details")

        score_table = pd.DataFrame(scored_records)

        st.dataframe(
            score_table,
            width="stretch",
            hide_index=True
        )

        # DOWNLOAD REPORT

        st.subheader("📥 Download Interview Report")

        report_records = []

        for record in history:

            score = extract_score(
                record.get("evaluation", "")
            )

            report_records.append({
                "Date": record.get("date", ""),
                "Role": record.get("role", ""),
                "Category": record.get("category", ""),
                "Question": record.get("question", ""),
                "Your Answer": record.get("answer", ""),
                "Score": score if score is not None else "Not Available",
                "Gemini Feedback": record.get("evaluation", "")
            })

        report_df = pd.DataFrame(report_records)

        csv_data = report_df.to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            label="⬇️ Download My Interview Report",
            data=csv_data,
            file_name="Interview_Performance_Report.csv",
            mime="text/csv"
        )

    else:

        st.info("No recognizable scores found.")

    # PREVIOUS ATTEMPTS

    st.subheader("📝 Previous Interview Attempts")

    for index, record in enumerate(reversed(history), start=1):

        with st.expander(
            f"Attempt {index} | "
            f"{record.get('role', 'Unknown')} | "
            f"{record.get('date', '')}"
        ):

            st.write("**Category:**", record.get("category", ""))
            st.write("**Question:**", record.get("question", ""))
            st.write("**Your Answer:**", record.get("answer", ""))

            st.subheader("Gemini AI Feedback")

            st.markdown(
                clean_evaluation_text(
                    record.get("evaluation", "")
                )
            )

    # =====================================
    # PERFORMANCE IMPROVEMENT ANALYSIS
    # =====================================

    st.divider()

    st.header("🧠 Interview Performance Improvement Analysis")

    analysis = analyze_interview_performance(history)

    if analysis["total_attempts"] > 0:

        st.subheader("📊 Your Performance Summary")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Analyzed Attempts",
                analysis["total_attempts"]
            )

        with col2:

            st.metric(
                "Average Performance",
                f"{analysis['average_score']}/100"
            )

        st.info(analysis["trend"])

        # WEAK AREAS

        st.subheader("⚠️ Your Weak Areas")

        if analysis["weak_areas"]:

            for index, area in enumerate(
                reversed(analysis["weak_areas"]),
                start=1
            ):

                with st.expander(
                    f"Weak Areas - Attempt {index}",
                    expanded=(index == 1)
                ):

                    if isinstance(area, dict):

                        st.write("**Question:**", area.get("question", ""))
                        st.write("**Role:**", area.get("role", ""))

                        st.markdown(
                            clean_evaluation_text(
                                area.get("content", "")
                            )
                        )

                    else:

                        st.markdown(
                            clean_evaluation_text(area)
                        )

        else:

            st.info(
                "No missing points were identified "
                "in the saved evaluations."
            )

        # RECOMMENDATIONS

        st.subheader("🎯 Improvement Recommendations")

        if analysis["recommendations"]:

            for index, recommendation in enumerate(
                reversed(analysis["recommendations"]),
                start=1
            ):

                with st.expander(
                    f"Recommendations - Attempt {index}",
                    expanded=(index == 1)
                ):

                    if isinstance(recommendation, dict):

                        st.write(
                            "**Question:**",
                            recommendation.get("question", "")
                        )

                        st.write(
                            "**Role:**",
                            recommendation.get("role", "")
                        )

                        st.markdown(
                            clean_evaluation_text(
                                recommendation.get("content", "")
                            )
                        )

                    else:

                        st.markdown(
                            clean_evaluation_text(recommendation)
                        )

        else:

            st.info("No recommendations found.")

        # NEXT PRACTICE SUGGESTIONS

        st.subheader("📌 Next Practice Suggestions")

        if analysis["average_score"] < 50:

            st.warning(
                "Focus on basic definitions, key features "
                "and practical examples."
            )

        elif analysis["average_score"] < 75:

            st.info(
                "Improve technical depth and explain concepts "
                "with examples."
            )

        else:

            st.success(
                "Good progress! Practice advanced questions "
                "and mock interviews."
            )

    else:

        st.info(
            "Complete an interview to generate performance analysis."
        )

    # =====================================
    # CLEAR HISTORY
    # =====================================

    st.divider()

    st.subheader("🗑️ Manage Interview History")

    confirm_delete = st.checkbox(
        "I understand that all interview records "
        "will be permanently deleted."
    )

    if st.button(
        "Clear Interview History",
        disabled=not confirm_delete
    ):

        clear_interview_history()

        st.success("Interview history cleared successfully!")

        st.rerun()

else:

    st.info(
        "No interview history available yet. "
        "Complete an interview evaluation to see it here."
    )


# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "AI-Powered Career & Placement Assistant | "
    "Powered by Google Gemini AI"
)
