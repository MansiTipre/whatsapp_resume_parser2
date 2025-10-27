import re
import pdfplumber
from docx import Document

def extract_text_from_pdf(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text

def extract_text_from_docx(file_path):
    doc = Document(file_path)
    return "\n".join([p.text for p in doc.paragraphs])

def extract_text_from_file(file_path):
    if file_path.endswith(".pdf"):
        return extract_text_from_pdf(file_path)
    elif file_path.endswith(".docx"):
        return extract_text_from_docx(file_path)
    else:
        return ""

def parse_resume(text):
    candidate = {}
    candidate["email"] = re.search(r"[\w\.-]+@[\w\.-]+", text).group(0) if re.search(r"[\w\.-]+@[\w\.-]+", text) else ""
    candidate["phone"] = re.search(r"\+?\d[\d\s-]{8,}", text).group(0) if re.search(r"\+?\d[\d\s-]{8,}", text) else ""
    candidate["name"] = text.split("\n")[0] if text else ""
    return candidate
