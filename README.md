# AI Recruitment Screening & Interview Intelligence Platform

## Overview

An enterprise-level AI-powered recruitment platform that automates candidate screening, ATS analysis, resume parsing, AI-generated recruiter summaries, and interview question generation using Azure OpenAI and intelligent document processing.

The system supports PDF, DOCX, and TXT resume/job description analysis with complete execution logging for every recruitment workflow.

---

# Features

- Resume Parsing
- ATS Score Analysis
- AI Candidate Evaluation
- AI Interview Question Generation
- Hiring Recommendation
- PDF/DOCX/TXT Support
- FastAPI Backend
- Streamlit Frontend
- Azure OpenAI Integration
- Execution Logging System
- Timestamp-based Workflow Tracking

---

# Tech Stack

## Backend
- Python
- FastAPI

## Frontend
- Streamlit

## AI/LLM
- Azure OpenAI
- LangChain

## Document Processing
- PyPDF2
- python-docx

## Other Tools
- Docker
- GitHub

---

# Architecture

```text
Frontend (Streamlit)
        ↓
FastAPI Backend
        ↓
Document Parsing Engine
        ↓
Azure OpenAI
        ↓
ATS Analysis + Candidate Summary
        ↓
Interview Question Generation
        ↓
Execution Logging System
```

---

# Supported File Formats

## Resume Upload
- PDF
- DOCX
- TXT

## Job Description Upload
- PDF
- DOCX
- TXT

---

# Workflow

1. Upload Resume
2. Upload Job Description
3. Extract Document Text
4. ATS Analysis
5. AI Candidate Summary
6. Interview Question Generation
7. Store Execution Logs

---

# Logging System

Each execution creates a separate timestamp-based log folder.

Example:

```text
logs/run_20260522_143522/
```

Generated files:
- Uploaded Resume
- Uploaded JD
- Extracted Resume Text
- Extracted JD Text
- ATS Analysis
- Candidate Summary
- Interview Questions

---

# Installation

## Clone Repository

```bash
git clone https://github.com/your-username/AI-Recruitment-Platform.git
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

### Windows

```bash
venv\Scripts\activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Configure Environment Variables

Create `.env`

```env
AZURE_OPENAI_API_KEY=your_key
AZURE_OPENAI_ENDPOINT=your_endpoint
AZURE_OPENAI_DEPLOYMENT=gpt-4o-mini
AZURE_OPENAI_API_VERSION=2024-02-15-preview

AZURE_DOC_INTELLIGENCE_KEY=your_key
AZURE_DOC_INTELLIGENCE_ENDPOINT=your_endpoint
```

---

# Run Backend

```bash
uvicorn backend.main:app --reload
```

Backend:
```text
http://127.0.0.1:8000
```

Swagger Docs:
```text
http://127.0.0.1:8000/docs
```

---

# Run Frontend

```bash
streamlit run frontend/app.py
```

---

# Example Output

- ATS Analysis
- Matching Skills
- Missing Skills
- Hiring Recommendation
- AI Candidate Summary
- Technical Interview Questions

---

# Future Improvements

- Authentication System
- Recruiter Dashboard
- Candidate Ranking
- Vector Search
- Semantic Similarity Matching
- Multi-Agent AI Workflows
- Cloud Deployment

---

# Resume Description

Developed an enterprise AI recruitment platform leveraging Azure OpenAI for ATS analysis, AI-generated recruiter summaries, intelligent resume-job description matching, and interview question generation using FastAPI and Streamlit with complete workflow logging and multi-format document support.

---

# Author

Sravya