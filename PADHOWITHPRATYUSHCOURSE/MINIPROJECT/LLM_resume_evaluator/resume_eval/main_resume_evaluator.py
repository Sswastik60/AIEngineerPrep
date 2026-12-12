from pathlib import Path
from pypdf import PdfReader
from docx import Document
resumes_folder=Path(r"C:\Users\91700\Desktop\PROJECT\AIENGINEER\AIEngineerPrep\PADHOWITHPRATYUSHCOURSE\MINIPROJECT\LLM_resume_evaluator\Resumes")
hr_requirements_folder=Path(r"C:\Users\91700\Desktop\PROJECT\AIENGINEER\AIEngineerPrep\PADHOWITHPRATYUSHCOURSE\MINIPROJECT\LLM_resume_evaluator\HR_requirement")

for file in resumes_folder.iterdir():

    if file.suffix.lower() == ".txt":
        text = file.read_text(encoding="utf-8")

    elif file.suffix.lower() == ".pdf":
        reader = PdfReader(file)
        text = "\n".join(page.extract_text() or "" for page in reader.pages)

    elif file.suffix.lower() == ".docx":
        document = Document(file)
        text = "\n".join(paragraph.text for paragraph in document.paragraphs)

    else:
        continue  # Skip unsupported files

    print(f"\n--- {file.name} ---")
    print(text)
