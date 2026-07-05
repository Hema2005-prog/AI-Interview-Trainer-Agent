import streamlit as st


def show_footer():

    st.divider()

    st.markdown(
        """
        <div style="text-align:center;padding:20px;opacity:0.85">

        ❤️ Developed by <b>  ANIL KUMAR NAYAK  </b> •
       

        <br><br>

        © 2026 AI Interview Trainer Agent

        </div>
        """,
        unsafe_allow_html=True,
    )
