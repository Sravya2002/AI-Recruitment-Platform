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


def calculate_ats_score(resume_text, jd_text):

    prompt = f"""
    You are an AI ATS analyzer.

    Compare the resume with the job description.

    Resume:
    {resume_text}

    Job Description:
    {jd_text}

    Return:
    1. ATS Score out of 100
    2. Matching skills
    3. Missing skills
    4. Hiring recommendation

    Keep response short and professional.
    """

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are an expert AI recruiter."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content