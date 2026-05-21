import streamlit as st
import requests

st.set_page_config(
    page_title="AI Recruitment Platform"
)

st.title("AI Recruitment Screening Platform")

resume = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx","txt"]
)

jd = st.file_uploader(
    "Upload Job Description",
    type=["txt","pdf","docx"]
)

if st.button("Analyze Candidate"):

    if resume and jd:

        files = {
            "resume": (
                resume.name,
                resume.getvalue(),
                resume.type
            ),
            "jd": (
                jd.name,
                jd.getvalue(),
                jd.type
            )
        }

        response = requests.post(
            "http://127.0.0.1:8000/analyze",
            files=files
        )

        data = response.json()

        st.subheader("ATS Analysis")
        st.write(data["ats_analysis"])

        st.subheader("Run Logs")

        st.write(data["run_folder"])

        st.subheader("Candidate Summary")
        st.write(data["summary"])

        st.subheader("Interview Questions")
        st.write(data["interview_questions"])