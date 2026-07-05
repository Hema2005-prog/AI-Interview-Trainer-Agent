import streamlit as st


def show_hero():

    st.markdown(
        """
        <div class="hero">
            <h1>🤖 AI Interview Trainer Agent</h1>
            <p>AI Powered Resume Analysis • Technical Interview Simulator • Personalized Learning Roadmap</p>
            <h3>🚀 Prepare Smarter • Perform Better • Get Hired</h3>
        </div>
        """,
        unsafe_allow_html=True,
    )
