# text_extractor.py
import pdfplumber
from docx import Document
import os
def extract_text(file_path):
    """
    Accepts a PDF, DOCX, or TXT file and returns plain text.
    """
    if not os.path.exists(file_path):
        print(f"⚠️ File not found: {file_path}")
        return ""

    text = ""
    extension = os.path.splitext(file_path)[1].lower()
    if extension == ".pdf":
        try:
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
        except Exception as e:
            print(f"❌ Error reading PDF: {e}")
    elif extension == ".docx":
        try:
            doc = Document(file_path)
            for para in doc.paragraphs:
                if para.text.strip():
                    text += para.text + "\n"
        except Exception as e:
            print(f"❌ Error reading DOCX: {e}")
    elif extension == ".txt":
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()
        except Exception as e:
            print(f"❌ Error reading TXT: {e}")
    else:
        print(f"⚠️ Unsupported file type: {extension}")
    return text
def clean_text(text):
    """
    Cleans up extracted text: removes extra spaces and blank lines.
    """
    lines = text.split("\n")
    cleaned_lines = [line.strip() for line in lines if line.strip() != ""]
    return "\n".join(cleaned_lines)
if __name__ == "__main__":
    print("=== Text Extractor ===")
    file_path = input("Enter the filename of the resume or JD (PDF/DOCX/TXT): ").strip()
    raw_text = extract_text(file_path)
    cleaned_text = clean_text(raw_text)
    if cleaned_text:
        print("\n--- Extracted Text ---")
        print(cleaned_text)
    else:
        print("❌ No text extracted. Check file path or format.")