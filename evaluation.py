import re
import streamlit as st

from ai.granite import ask_granite
from ai.roadmap import generate_learning_roadmap
from reports.pdf_report import generate_pdf


def show_evaluation(answers):

    if not st.session_state.interview_started:
        return

    if st.button("📊 Evaluate My Answers"):

        # Check for empty answers
        empty_questions = []

        for i, answer in enumerate(answers, start=1):

            if answer.strip() == "":
                empty_questions.append(str(i))

        if empty_questions:

            st.warning(
                f"⚠️ Please answer Question(s): {', '.join(empty_questions)} before evaluation."
            )

            return

        evaluation_prompt = f"""
You are an expert technical interviewer.

Interview Questions:

{st.session_state.questions}

Candidate Answers

Question 1:
{answers[0]}

Question 2:
{answers[1]}

Question 3:
{answers[2]}

Question 4:
{answers[3]}

Question 5:
{answers[4]}

Evaluate the candidate.

IMPORTANT RULES:

- Evaluate only the answers actually written by the candidate.
- Do not assume or imagine missing information.
- If an answer is empty, give 0 marks for that question.
- If an answer contains random characters, gibberish, repeated letters (e.g., "rrrrr", "asdfgh", "tttttt"), or meaningless text, give 0 marks for that question.
- If an answer is irrelevant to the question, give 0 marks for that question.
- Be a strict technical interviewer.
- If most answers are meaningless or irrelevant, the overall score should be below 20/100.
- Do not reward effort unless the answer demonstrates technical understanding.

Provide the report in this format.

## Overall Score
Give score out of 100.

## Strengths
- Point 1
- Point 2
- Point 3

## Weaknesses
- Point 1
- Point 2
- Point 3

## Suggestions
- Point 1
- Point 2
- Point 3

## Final Verdict
Give a short interview feedback.
"""

        with st.spinner("Evaluating your answers..."):

            st.session_state.evaluation = ask_granite(evaluation_prompt)

    if not st.session_state.evaluation:
        return

    evaluation = st.session_state.evaluation

    st.divider()

    st.subheader("📋 AI Interview Evaluation")

    st.write(evaluation)

    st.divider()

    st.subheader("🎯 Interview Score")

    score = None

    patterns = [
        r"(\d+)\s*/\s*100",
        r"(\d+)\s*out\s*of\s*100",
        r"Overall\s*Score[:\s]*(\d+)",
        r"Score[:\s]*(\d+)",
    ]

    for pattern in patterns:

        match = re.search(pattern, evaluation, re.IGNORECASE)

        if match:

            score = int(match.group(1))
            break

    if score is not None:

        st.metric("Overall Score", f"{score}/100")

        st.progress(score / 100)

        if score >= 80:
            st.success("🌟 Excellent Performance")

        elif score >= 60:
            st.info("👍 Good Performance")

        elif score >= 40:
            st.warning("⚠️ Average Performance")

        else:
            st.error("❌ Needs Improvement")

    else:

        st.warning("Score could not be extracted from the AI evaluation.")

    st.divider()

    if st.button("📥 Generate PDF Report"):

        generate_pdf(
            "Interview_Report.pdf",
            st.session_state.questions,
            answers,
            evaluation,
        )

        with open("Interview_Report.pdf", "rb") as pdf_file:

            st.download_button(
                "⬇️ Download Interview Report",
                pdf_file,
                file_name="Interview_Report.pdf",
                mime="application/pdf",
            )

    st.divider()

    if st.button("🗺️ Generate Learning Roadmap"):

        with st.spinner("Creating your roadmap..."):

            st.session_state.roadmap = generate_learning_roadmap(evaluation)

    if st.session_state.roadmap:

        st.subheader("🗺️ Personalized Learning Roadmap")

        st.write(st.session_state.roadmap)
