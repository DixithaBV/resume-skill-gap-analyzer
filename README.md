\# 🎯 Resume Skill Gap Analyzer



An AI-powered full-stack web application that analyzes the skill gap between a resume and a job description — giving instant match scores, missing skills, and personalized learning recommendations.



\## 🌐 Live Demo

👉 \*\*\[Try it here](https://resume-skill-gap-analyzer--dixithabv123.replit.app)\*\*



\## 📸 Features

\- 📄 Upload resume (TXT, PDF, DOC, DOCX)

\- 💼 Paste any job description

\- 📊 Instant match percentage score

\- ✅ See matched skills (green)

\- ❌ See missing skills (red)

\- 💡 Bonus skills you have beyond the requirements

\- 🎯 Personalized action plan — what to learn next



\## 🛠️ Tech Stack

| Layer | Technology |

|-------|-----------|

| Backend | Python, FastAPI |

| Frontend | HTML, CSS, JavaScript |

| Hosting | Replit (full app), Vercel (frontend) |

| Version Control | GitHub |



\## 🚀 How to Run Locally

```bash

\# 1. Clone the repository

git clone https://github.com/DixithaBV/resume-skill-gap-analyzer.git

cd resume-skill-gap-analyzer



\# 2. Create and activate virtual environment

python -m venv venv

venv\\Scripts\\activate   # Windows



\# 3. Install dependencies

pip install -r requirements.txt



\# 4. Run the server

python main.py



\# 5. Open in browser

http://localhost:8000/docs

```



\## 📁 Project Structure

```

resume-skill-gap-analyzer/

├── main.py           # FastAPI backend \& API routes

├── analyzer.py       # Skill analysis logic

├── extractor.py      # Skill extraction from text

├── scorer.py         # Match percentage scoring

├── requirements.txt  # Python dependencies

├── frontend/

│   └── index.html    # Frontend UI

```



\## 📬 API Endpoints

| Method | Endpoint | Description |

|--------|----------|-------------|

| GET | `/` | Health check |

| POST | `/analyze` | Analyze resume vs job description |



\## 👩‍💻 Author

\*\*Dixitha BV\*\* — \[GitHub](https://github.com/DixithaBV)



Built as part of CODSOFT Java Development Internship (Bonus Project)

