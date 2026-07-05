import streamlit as st


def show_sidebar():

    with st.sidebar:

        st.title("🚀 Dashboard")

        st.info("Version 1.0")

        st.subheader("✅ Features")

        st.success("Resume Analysis")
        st.success("Skill Extraction")
        st.success("AI Interview")
        st.success("AI Evaluation")
        st.success("Score Card")
        st.success("PDF Report")
        st.success("Learning Roadmap")

        st.divider()

        st.subheader("📈 Progress")

        st.progress(0.75)

        st.write("Project Completion: 75%")

        st.divider()

        st.subheader("🛠 Upcoming")

        st.write("👨‍💼 HR Interview")
        st.write("🎤 Voice Interview")
