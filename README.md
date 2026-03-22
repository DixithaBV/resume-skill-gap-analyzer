# Resume Skill Gap Analyzer

An AI-powered web app that analyzes the skill gap between your resume and a job description. Get instant match scores, missing skills, and personalized learning recommendations.

## Live Demo

Try it here: https://resume-skill-gap-analyzer--dixithabv123.replit.app

## Features

- Upload resume (TXT, PDF, DOC, DOCX)
- Paste any job description
- Instant match percentage score
- See matched skills and missing skills
- Personalized action plan on what to learn next

## Tech Stack

| Layer           | Technology            |
| --------------- | --------------------- |
| Backend         | Python, FastAPI       |
| Frontend        | HTML, CSS, JavaScript |
| Hosting         | Replit, Vercel        |
| Version Control | GitHub                |

## How to Run Locally

Step 1 - Clone the repo:
git clone https://github.com/DixithaBV/resume-skill-gap-analyzer.git

Step 2 - Activate virtual environment:
venv\Scripts\activate

Step 3 - Install dependencies:
pip install -r requirements.txt

Step 4 - Run the server:
python main.py

Step 5 - Open in browser:
http://localhost:8000/docs

## Project Structure

main.py — FastAPI backend and API routes
analyzer.py — Skill analysis logic
extractor.py — Skill extraction from text
scorer.py — Match percentage scoring
requirements.txt — Python dependencies
frontend/index.html — Frontend UI

## Author

Dixitha BV
GitHub: https://github.com/DixithaBV
Built as part of CODSOFT Java Development Internship
