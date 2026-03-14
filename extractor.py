import spacy
import pdfplumber
import re

nlp = spacy.load("en_core_web_sm")

SKILL_KEYWORDS = [
    "python", "java", "javascript", "typescript", "c++", "c#", "ruby", "go",
    "react", "angular", "vue", "nodejs", "fastapi", "django", "flask",
    "machine learning", "deep learning", "nlp", "computer vision",
    "tensorflow", "pytorch", "keras", "scikit-learn",
    "sql", "mysql", "postgresql", "mongodb", "redis",
    "aws", "azure", "gcp", "docker", "kubernetes", "git",
    "html", "css", "rest api", "graphql", "linux", "agile", "scrum"
]

def extract_text_from_pdf(file_bytes):
    text = ""
    with pdfplumber.open(file_bytes) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text.lower()

def extract_skills(text):
    found_skills = []
    for skill in SKILL_KEYWORDS:
        if skill.lower() in text:
            found_skills.append(skill)
    return list(set(found_skills))