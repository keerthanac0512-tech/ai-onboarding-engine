import pdfplumber
from docx import Document
import re

# Extract text from different file types
def extract_text(file_path):
    if file_path.endswith(".pdf"):
        with pdfplumber.open(file_path) as pdf:
            return "\n".join([page.extract_text() or "" for page in pdf.pages])

    elif file_path.endswith(".docx"):
        doc = Document(file_path)
        return "\n".join([para.text for para in doc.paragraphs])

    elif file_path.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    else:
        raise ValueError("Unsupported file format")


# Clean text
def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    return text.lower()


# Extract basic info from resume
def extract_basic_info(text):
    data = {
        "name": "",
        "contact": "",
        "education": [],
        "experience": [],
        "skills": []
    }

    # Name (first line assumption)
    data["name"] = text.split("\n")[0]

    # Email
    email = re.findall(r'\S+@\S+', text)
    if email:
        data["contact"] = email[0]

    # Skills (basic keywords)
    skill_keywords = ["python", "java", "sql", "machine learning", "html", "css"]

    for skill in skill_keywords:
        if skill in text:
            data["skills"].append(skill)

    return data


# Main resume parser
def parse_resume(file_path):
    try:
        text = extract_text(file_path)
        text = clean_text(text)

        if not text:
            return {"error": "Empty or unreadable file"}

        return extract_basic_info(text)

    except Exception as e:
        return {"error": str(e)}
if __name__ == "__main__":
    result = parse_resume("my_resume.pdf")
    print(result)