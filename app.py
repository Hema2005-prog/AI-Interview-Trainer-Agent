import streamlit as st
from pathlib import Path

from ui.sidebar import show_sidebar
from ui.hero import show_hero
from ui.upload import (
    show_upload,
    show_resume_preview,
    show_skills,
)
from ui.interview import (
    show_interview,
    show_questions,
)
from ui.evaluation import show_evaluation
from ui.footer import show_footer

from ai.granite import ask_granite

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="AI Interview Trainer Agent",
    page_icon="🤖",
    layout="wide",
)

# ==========================================================
# Load CSS
# ==========================================================

css_file = Path("assets/style.css")

if css_file.exists():

    with open(css_file, "r", encoding="utf-8") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True,
        )

# ==========================================================
# Session State
# ==========================================================

if "questions" not in st.session_state:
    st.session_state.questions = ""

if "interview_started" not in st.session_state:
    st.session_state.interview_started = False

if "evaluation" not in st.session_state:
    st.session_state.evaluation = ""

if "roadmap" not in st.session_state:
    st.session_state.roadmap = ""

# ==========================================================
# Sidebar
# ==========================================================

show_sidebar()

# ==========================================================
# Hero
# ==========================================================

show_hero()

# ==========================================================
# Resume Upload
# ==========================================================

with st.container(border=True):

    uploaded_file, resume_text, skills = show_upload()

# ==========================================================
# Resume Processing
# ==========================================================

if uploaded_file is not None:

    show_resume_preview(resume_text)

    show_skills(skills)

    show_interview(skills)

    answers = show_questions()
    # ==========================================================
    # Evaluation
    # ==========================================================

    if answers is not None:

        show_evaluation(answers)

# ==========================================================
# Gemini API Test
# ==========================================================

st.divider()

with st.container(border=True):

    st.subheader("🧪 IBM Granite Test")

    if st.button("Test IBM Granite"):

        with st.spinner("Connecting to Granite..."):

            try:

                response = ask_granite("Say hello in one short sentence.")

                st.success("Connected Successfully!")

                st.write(response)

            except Exception as e:

                st.error(e)

# ==========================================================
# Footer
# ==========================================================

show_footer()
