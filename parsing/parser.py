# structured_parser.py
import re
import json
import os
from text_extractor import extract_text, clean_text
def extract_name(text):
    for line in text.split("\n"):
        if "name" in line.lower():
            return line.split(":")[-1].strip()
    for line in text.split("\n"):
        words = line.strip().split()
        if 1 <= len(words) <= 3 and all(w[0].isupper() for w in words if w.isalpha()):
            return line.strip()
    return "Not Found"
def extract_email(text):
    match = re.search(r'\S+@\S+', text)
    return match.group() if match else "Not Found"
def extract_phone(text):
    match = re.search(r'(\+91[\s-]?)?(\d{5}[\s-]?\d{5})', text)
    if match:
        return re.sub(r'\D', '', match.group())
    return "Not Found"
def extract_skills(text):
    """
    Scan the entire text and pick up skills anywhere.
    """
    skills_list = [
        "python", "java", "c++", "sql", "machine learning",
        "html", "css", "javascript", "react",
        "data analysis", "aws", "django", "flask",
        "tensorflow", "pandas", "numpy"
    ]
    text_lower = text.lower()
    found = []
    for skill in skills_list:
        if skill in text_lower and skill.capitalize() not in found:
            found.append(skill.capitalize())
    return found if found else ["Not Found"]
def extract_education(text):
    keywords = ["b.tech", "m.tech", "bsc", "msc", "degree", "be", "b.e", "bachelor", "master"]
    found = []
    for word in keywords:
        if word.lower() in text.lower():
            found.append(word.capitalize())
    return found
def extract_experience(text):
    exp = []
    for line in text.split("\n"):
        if any(k in line.lower() for k in ["year", "experience", "worked"]):
            exp.append(line.strip())
    return exp
def parse_resume(file_path):
    if not os.path.exists(file_path):
        print(f"⚠️ File not found: {file_path}")
        return None
    text = clean_text(extract_text(file_path))
    if not text:
        print("❌ No text extracted. Check the file content or format.")
        return None
    data = {
        "name": extract_name(text),
        "contact": {
            "email": extract_email(text),
            "phone": extract_phone(text)
        },
        "education": extract_education(text),
        "experience": extract_experience(text),
        "skills": extract_skills(text)
    }
    return data
if __name__ == "__main__":
    print("=== Resume / JD Parser ===")
    print("Type 'exit' to quit.\n")
    while True:
        files_input = input(
            "Enter filenames of resumes/JDs separated by commas (PDF/DOCX/TXT): "
        ).strip()
        if files_input.lower() == "exit":
            print("Exiting Structured Parser. Goodbye!")
            break
        file_list = [f.strip() for f in files_input.split(",") if f.strip() != ""]
        if not file_list:
            print("⚠️ No valid files entered. Try again.\n")
            continue
        for file_path in file_list:
            print(f"\nParsing file: {file_path}")
            result = parse_resume(file_path)
            if result:
                print(json.dumps(result, indent=4))
                output_file = os.path.splitext(file_path)[0] + "_output.json"
                with open(output_file, "w") as f:
                    json.dump(result, f, indent=4)
                print(f"✅ JSON saved as {output_file}")
            else:
                print(f"⚠️ Failed to parse {file_path}")