# 🔍 Resume Skill Gap Analyzer

An AI-powered web app that analyzes the skill gap between your resume and a job description. Get instant match scores, missing skills, and personalized learning recommendations.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![spaCy](https://img.shields.io/badge/spaCy-09A3D5?style=flat-square&logo=spacy&logoColor=white)
![Replit](https://img.shields.io/badge/Deployed-Replit-667881?style=flat-square&logo=replit&logoColor=white)

---

## 🌐 Live Demo

**Try it now:** [https://resume-skill-gap-analyzer--dixithabv123.replit.app](https://resume-skill-gap-analyzer--dixithabv123.replit.app)

---

## ✨ Features

- 📄 Upload resume in TXT, PDF, DOC, or DOCX format
- 📋 Paste any job description
- 📊 Instant **match percentage score**
- ✅ See **matched skills** you already have
- ❌ See **missing skills** you need to learn
- 🎯 Get a **personalized action plan** on what to learn next

---

## 🛠 Tech Stack

| Layer           | Technology                        |
| --------------- | --------------------------------- |
| Backend         | Python, FastAPI                   |
| NLP / AI        | spaCy, skill extraction logic     |
| Frontend        | HTML, CSS, JavaScript             |
| Hosting         | Replit                            |
| Version Control | GitHub                            |

---

## 🚀 How to Run Locally

**Step 1 — Clone the repo:**
```bash
git clone https://github.com/DixithaBV/resume-skill-gap-analyzer.git
cd resume-skill-gap-analyzer
```

**Step 2 — Create and activate virtual environment:**
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

**Step 3 — Install dependencies:**
```bash
pip install -r requirements.txt
```

**Step 4 — Run the server:**
```bash
python main.py
```

**Step 5 — Open in browser:**
```
http://localhost:8000
```

> For API documentation: `http://localhost:8000/docs`

---

## 📁 Project Structure

```
resume-skill-gap-analyzer/
├── main.py            # FastAPI backend and API routes
├── analyzer.py        # Skill analysis logic
├── extractor.py       # Skill extraction from text
├── scorer.py          # Match percentage scoring
├── requirements.txt   # Python dependencies
└── frontend/
    └── index.html     # Frontend UI
```

---

## 📌 How It Works

1. User uploads their resume (PDF/DOCX/TXT)
2. User pastes a job description
3. NLP engine extracts skills from both texts
4. Scorer calculates match percentage
5. App returns matched skills, missing skills, and a learning action plan

---

## 👤 Author

**Dixitha BV** — AIML Engineering Student

- 🐙 GitHub: [@DixithaBV](https://github.com/DixithaBV)
- 💼 LinkedIn: [Dixitha BV](https://linkedin.com/in/dixitha-bv-9467a9359)
- 📧 Email: dixithabv123@gmail.com

---

> ⭐ Star this repo if you find it helpful!
