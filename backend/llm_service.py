import os
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

model = os.getenv("AZURE_OPENAI_DEPLOYMENT")


def generate_candidate_summary(resume_text, jd_text):

    prompt = f"""
    Analyze this candidate profile against the job description.

    Resume:
    {resume_text}

    Job Description:
    {jd_text}

    Generate:
    1. Candidate Summary
    2. Key Strengths
    3. Missing Skills
    4. Final Recommendation
    """

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content


def generate_interview_questions(resume_text):

    prompt = f"""
    Generate 10 technical interview questions
    based on this resume.

    Resume:
    {resume_text}
    """

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.5
    )

    return response.choices[0].message.content