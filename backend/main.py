import os
from datetime import datetime

from fastapi import FastAPI, UploadFile, File

from backend.parser import extract_resume_text
from backend.ats_engine import calculate_ats_score

from backend.llm_service import (
    generate_candidate_summary,
    generate_interview_questions
)

app = FastAPI()

os.makedirs("logs", exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "AI Recruitment Platform Running"
    }


@app.post("/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    jd: UploadFile = File(...)
):

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    run_folder = f"logs/run_{timestamp}"

    os.makedirs(run_folder, exist_ok=True)

    # Save uploaded files

    resume_path = os.path.join(
        run_folder,
        resume.filename
    )

    jd_path = os.path.join(
        run_folder,
        jd.filename
    )

    with open(resume_path, "wb") as f:
        f.write(await resume.read())

    with open(jd_path, "wb") as f:
        f.write(await jd.read())

    # Extract text

    resume_text = extract_resume_text(resume_path)

    jd_text = extract_resume_text(jd_path)

    # Save extracted text

    with open(
        os.path.join(run_folder, "resume_text.txt"),
        "w",
        encoding="utf-8"
    ) as f:
        f.write(resume_text)

    with open(
        os.path.join(run_folder, "jd_text.txt"),
        "w",
        encoding="utf-8"
    ) as f:
        f.write(jd_text)

    # ATS Analysis

    ats_result = calculate_ats_score(
        resume_text,
        jd_text
    )

    with open(
        os.path.join(run_folder, "ats_analysis.txt"),
        "w",
        encoding="utf-8"
    ) as f:
        f.write(ats_result)

    # Summary

    summary = generate_candidate_summary(
        resume_text,
        jd_text
    )

    with open(
        os.path.join(run_folder, "candidate_summary.txt"),
        "w",
        encoding="utf-8"
    ) as f:
        f.write(summary)

    # Questions

    questions = generate_interview_questions(
        resume_text
    )

    with open(
        os.path.join(run_folder, "interview_questions.txt"),
        "w",
        encoding="utf-8"
    ) as f:
        f.write(questions)

    return {
        "run_folder": run_folder,
        "ats_analysis": ats_result,
        "summary": summary,
        "interview_questions": questions
    }