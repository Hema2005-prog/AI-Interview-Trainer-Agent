import streamlit as st

from utils.resume_parser import extract_resume_text
from utils.skill_extractor import extract_skills


def show_upload():

    st.subheader("📄 Resume Upload")

    uploaded_file = st.file_uploader("Choose your Resume (PDF)", type=["pdf"])

    if uploaded_file is None:
        return None, None, None

    st.success("✅ Resume uploaded successfully!")

    st.write(f"**File Name:** {uploaded_file.name}")
    st.write(f"**File Size:** {round(uploaded_file.size / 1024, 2)} KB")

    resume_text = extract_resume_text(uploaded_file)

    skills = extract_skills(resume_text)

    return uploaded_file, resume_text, skills


def show_resume_preview(resume_text):

    with st.container(border=True):

        st.subheader("📄 Resume Preview")

        st.text_area("Extracted Resume", resume_text, height=250)


def show_skills(skills):

    with st.container(border=True):

        st.subheader("🧠 Detected Skills")

        if skills:

            st.success("Skills detected successfully!")

            cols = st.columns(4)

            for index, skill in enumerate(skills):

                cols[index % 4].success(skill)

        else:

            st.warning("No skills detected.")
