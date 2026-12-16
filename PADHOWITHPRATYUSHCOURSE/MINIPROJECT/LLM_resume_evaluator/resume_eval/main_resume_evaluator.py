import os
import json
from pathlib import Path
from typing import Literal
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field
from pypdf import PdfReader
from docx import Document


# ==============================================================================
# DAY 1: Load API Key & Set Up Groq Client
# ==============================================================================
# Load the .env file located in this same folder (resume_eval/.env)
env_path = Path(__file__).parent / ".env"
load_dotenv(env_path)
load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY is not set in the environment variables.")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"


# ==============================================================================
# DAY 4: Define Pydantic Schema & JSON Response Format
# ==============================================================================
# Pydantic tells the LLM the exact fields and data types we want back in JSON
class ResumeEvaluation(BaseModel):
    candidate_name: str
    years_of_experience: float
    matched_skills: list[str]
    missing_skills: list[str]
    experience_match: str
    project_relevance: str
    overall_score: int = Field(ge=0, le=100)
    fit_level: Literal["Strong Fit", "Moderate Fit", "Low Fit"]


# Convert our Pydantic model into a JSON schema to pass into the system prompt
schema = ResumeEvaluation.model_json_schema()

response_format = {
    "type": "json_object"
}


# ==============================================================================
# DAY 2: Set System Prompt (Role & Scoring Rules)
# ==============================================================================
system_prompt = f"""
You are an HR Technical Recruiter evaluating candidate resumes against an HR requirement.
Compare the candidate resume strictly against the HR requirement.
Do not assume skills or experience that are not written in the resume.

Scoring guide for overall_score (0 to 100):
- Skills match: 40 points
- Relevant experience: 30 points
- Relevant projects: 20 points
- Education: 10 points

Fit level guide:
- 75 to 100 -> "Strong Fit"
- 45 to 74  -> "Moderate Fit"
- 0 to 44   -> "Low Fit"

Return ONLY valid JSON matching this schema:
{schema}
"""

message_system = {
    "role": "system",
    "content": system_prompt
}


# ==============================================================================
# STEP 3: Load HR Requirement (Folder or Default Text)
# ==============================================================================
hr_folder = Path(r"C:\Users\91700\Desktop\PROJECT\AIENGINEER\AIEngineerPrep\PADHOWITHPRATYUSHCOURSE\MINIPROJECT\LLM_resume_evaluator\HR_requirement")

# Default HR requirement used if the HR_requirement folder does not exist yet
hr_text = """
POSITION: Data Analyst

REQUIRED SKILLS
Python, SQL, Pandas, Machine Learning, Git

MINIMUM EXPERIENCE
2 years of relevant experience

REQUIRED PROJECT
Sales Forecasting
"""

if hr_folder.exists():
    for file in hr_folder.iterdir():
        if file.suffix.lower() == ".txt":
            hr_text = file.read_text(encoding="utf-8")
        elif file.suffix.lower() == ".pdf":
            reader = PdfReader(file)
            hr_text = "\n".join(page.extract_text() or "" for page in reader.pages)
        elif file.suffix.lower() == ".docx":
            document = Document(file)
            hr_text = "\n".join(paragraph.text for paragraph in document.paragraphs)


# ==============================================================================
# STEP 4: Read Each Resume & Evaluate with LLM (Day 1 + Day 2 + Day 3 + Day 4)
# ==============================================================================
resumes_folder = Path(r"C:\Users\91700\Desktop\PROJECT\AIENGINEER\AIEngineerPrep\PADHOWITHPRATYUSHCOURSE\MINIPROJECT\LLM_resume_evaluator\Resumes")

all_evaluations = []

for file in resumes_folder.iterdir():

    # Read resume text based on file extension
    if file.suffix.lower() == ".txt":
        resume_text = file.read_text(encoding="utf-8")

    elif file.suffix.lower() == ".pdf":
        reader = PdfReader(file)
        resume_text = "\n".join(page.extract_text() or "" for page in reader.pages)

    elif file.suffix.lower() == ".docx":
        document = Document(file)
        resume_text = "\n".join(paragraph.text for paragraph in document.paragraphs)

    else:
        continue  # Skip unsupported files

    print(f"\n================ {file.name} ================")

    # Build the user prompt combining the HR requirement and this candidate's resume
    role = "user"
    prompt = f"""
Compare the following resume against the HR requirement and evaluate the candidate.

HR REQUIREMENT:
{hr_text}

CANDIDATE RESUME:
{resume_text}
"""
    message = {"role": role, "content": prompt}
    messages = [message_system, message]

    # DAY 2 & DAY 3: temperature=0 keeps scoring consistent; max_tokens limits output length
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        response_format=response_format,
        temperature=0,
        max_tokens=1000,
    )

    # DAY 3: Check token usage and finish_reason (stop vs length)
    usage = response.usage
    finish_reason = response.choices[0].finish_reason
    print(f"Tokens used: {usage.prompt_tokens} prompt + {usage.completion_tokens} completion = {usage.total_tokens} total | finish_reason: {finish_reason}")

    # DAY 4: Read JSON string -> json.loads -> Pydantic object
    answer = response.choices[0].message.content
    data_file = json.loads(answer)
    evaluation = ResumeEvaluation(**data_file)

    # Store each validated Pydantic object for final ranking
    all_evaluations.append(evaluation)

    # Print each field from the Pydantic object (using model_dump() in Pydantic v2)
    print("Resume Evaluation:")
    for key, value in evaluation.model_dump().items():
        print(f"  {key}: {value}")


# ==============================================================================
# STEP 5: Rank All Candidates by Overall Score (Highest to Lowest)
# ==============================================================================
def get_score(item):
    return item.overall_score


all_evaluations.sort(key=get_score, reverse=True)

print("\n================ FINAL RANKING ================")
rank = 1
for item in all_evaluations:
    print(f"{rank}. {item.candidate_name} -> {item.overall_score}/100 ({item.fit_level})")
    rank += 1
# completed mini project 1