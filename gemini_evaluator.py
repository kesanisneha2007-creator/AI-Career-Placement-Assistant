
import os
import time
import streamlit as st

from dotenv import load_dotenv
from google import genai

# Load API key from local .env file
load_dotenv()

# First check local environment
API_KEY = os.getenv("GEMINI_API_KEY")

# If not available, check Streamlit Cloud Secrets
if not API_KEY:
    try:
        API_KEY = st.secrets["GEMINI_API_KEY"]
    except (KeyError, FileNotFoundError):
        API_KEY = None

if not API_KEY:
    raise ValueError(
        "Gemini API key not found. "
        "Check your .env file or Streamlit Secrets."
    )

client = genai.Client(api_key=API_KEY)


def evaluate_with_gemini(question, answer, category):

    prompt = f"""
You are an expert placement interview evaluator.

Evaluate the student's answer.

Category: {category}
Question: {question}
Student Answer: {answer}

Evaluate:
1. Concept understanding
2. Technical correctness
3. Relevant points
4. Missing important concepts
5. Clarity of explanation

Return:
- Score out of 100
- Feedback
- Correct points
- Missing points
- Suggestions for improvement
- A better sample answer

Be supportive and beginner-friendly.
Do not give full marks just because the answer is long.

Always mention the score in this format:
Score: 75/100
"""

    for attempt in range(3):

        try:

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            if not response.text:
                raise ValueError(
                    "Gemini returned an empty response."
                )

            return response.text

        except Exception as e:

            error_message = str(e).lower()

            temporary_error = any(
                code in error_message
                for code in [
                    "503",
                    "unavailable",
                    "high demand",
                    "429",
                    "resource_exhausted",
                    "500",
                    "502",
                    "504",
                    "internal server error"
                ]
            )

            if temporary_error and attempt < 2:

                wait_time = 2 ** (attempt + 1)

                print(
                    f"Gemini temporarily unavailable. "
                    f"Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

            elif temporary_error:

                raise RuntimeError(
                    "Gemini is temporarily busy. "
                    "Please try again after a few minutes."
                ) from e

            else:

                raise RuntimeError(
                    f"Gemini evaluation failed: {e}"
                ) from e
