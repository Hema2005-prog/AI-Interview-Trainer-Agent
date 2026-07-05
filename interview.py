import streamlit as st

from ai.granite import ask_granite

# ==========================================================
# Start Interview
# ==========================================================


def show_interview(skills):

    if st.button("🚀 Start AI Interview"):

        prompt = f"""
You are a senior technical interviewer.

Candidate Skills:
{", ".join(skills)}

Generate exactly 5 technical interview questions based on the candidate's skills.

Output format:

1. Question
2. Question
3. Question
4. Question
5. Question

Requirements:
- Ask only technical interview questions.
- Use the candidate's skills.
- Keep each question concise.
- Do not provide answers.
- Do not explain the questions.
- Do not include notes, reminders, or instruction text.
- Return ONLY the five numbered questions.
"""

        with st.spinner("Generating Interview Questions..."):

            st.session_state.questions = ask_granite(prompt)

        st.session_state.interview_started = True


# ==========================================================
# Show Questions + Answer Boxes
# ==========================================================


def show_questions():

    if not st.session_state.interview_started:
        return None

    st.divider()

    with st.container(border=True):

        st.subheader("🧠 AI Interview Questions")

        st.write(st.session_state.questions)

    st.divider()

    with st.container(border=True):

        st.subheader("✍️ Your Answers")

        answer1 = st.text_area(
            "Answer for Question 1",
            key="answer1",
        )

        answer2 = st.text_area(
            "Answer for Question 2",
            key="answer2",
        )

        answer3 = st.text_area(
            "Answer for Question 3",
            key="answer3",
        )

        answer4 = st.text_area(
            "Answer for Question 4",
            key="answer4",
        )

        answer5 = st.text_area(
            "Answer for Question 5",
            key="answer5",
        )

    return [
        answer1,
        answer2,
        answer3,
        answer4,
        answer5,
    ]
