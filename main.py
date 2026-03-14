from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import re

app = FastAPI(
    title="Resume Skill Gap Detector",
    description="API to analyze skill gaps between resumes and job descriptions",
    version="0.1.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Common technical skills to detect
TECHNICAL_SKILLS = [
    # Programming Languages
    "python", "java", "javascript", "typescript", "c++", "c#", "go", "rust", "ruby", "php", "swift", "kotlin",
    # Web Frameworks
    "react", "react.js", "angular", "vue", "vue.js", "django", "flask", "spring boot", "node.js", "node", "express", "express.js", "fastapi", "next.js",
    # Databases
    "mysql", "postgresql", "mongodb", "redis", "cassandra", "sqlite", "oracle", "dynamodb", "sql",
    # Cloud & DevOps
    "aws", "azure", "gcp", "google cloud", "docker", "kubernetes", "jenkins", "gitlab ci", "github actions", "terraform", "ansible",
    # Tools & Others
    "git", "github", "postman", "jira", "linux", "unix", "graphql", "rest api", "restful", "microservices", "kafka", "rabbitmq",
    # Data Science
    "tensorflow", "pytorch", "pandas", "numpy", "scikit-learn", "spark", "hadoop", "matplotlib", "seaborn",
    # Mobile
    "react native", "flutter", "android", "ios", "swift", "kotlin",
    # Other
    "ci/cd", "agile", "scrum", "oop", "bootstrap", "tailwind", "css", "html", "jquery", "json"
]

def extract_skills(text: str) -> set:
    """Extract skills from text"""
    if not text:
        return set()
    
    text_lower = text.lower()
    found_skills = set()
    
    for skill in TECHNICAL_SKILLS:
        # Use word boundaries to avoid partial matches
        pattern = r'\b' + re.escape(skill.lower()) + r'\b'
        if re.search(pattern, text_lower):
            # Capitalize for display
            display_skill = skill.title() if skill.islower() else skill
            found_skills.add(display_skill)
    
    return found_skills

@app.get("/")
async def home():
    return {"message": "Resume Skill Gap Detector API is running!"}

@app.post("/analyze")
async def analyze(
    resume: UploadFile = File(..., description="Upload resume file (txt, pdf, or docx)"),
    job_description: str = Form(..., description="Paste job description text")
):
    """
    Analyze skill gaps between resume and job description
    
    Args:
        resume: Resume file upload
        job_description: Job description text
    
    Returns:
        Analysis results with matched skills, missing skills, and recommendations
    """
    try:
        # Read the uploaded resume file
        resume_content = await resume.read()
        
        # Try to decode with different encodings
        resume_text = None
        encodings = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1']
        
        for encoding in encodings:
            try:
                resume_text = resume_content.decode(encoding)
                break
            except (UnicodeDecodeError, AttributeError):
                continue
        
        if resume_text is None:
            raise HTTPException(
                status_code=400, 
                detail="Unable to read resume file. Please ensure it's a text file with proper encoding."
            )
        
        # Validate inputs
        if not resume_text.strip():
            raise HTTPException(status_code=400, detail="Resume file is empty")
        
        if not job_description.strip():
            raise HTTPException(status_code=400, detail="Job description is empty")
        
        # Extract skills from resume and job description
        resume_skills = extract_skills(resume_text)
        job_skills = extract_skills(job_description)
        
        # Find matching and missing skills
        matched_skills = resume_skills.intersection(job_skills)
        missing_skills = job_skills - resume_skills
        extra_skills = resume_skills - job_skills  # Skills in resume not required
        
        # Calculate match percentage
        if len(job_skills) > 0:
            match_percentage = round((len(matched_skills) / len(job_skills)) * 100, 2)
        else:
            match_percentage = 0.0
        
        # Generate recommendations based on match percentage
        recommendations = []
        
        if missing_skills:
            top_missing = sorted(list(missing_skills))[:5]
            recommendations.append(f"Priority skills to learn: {', '.join(top_missing)}")
        
        if match_percentage < 50:
            recommendations.append("⚠️ Significant skill gap detected. Focus on acquiring core technologies.")
            recommendations.append("Consider online courses, bootcamps, or certifications for missing skills.")
            recommendations.append("Start with the most in-demand skills first.")
        elif match_percentage < 75:
            recommendations.append("✓ Good foundation! Build expertise in the missing skills.")
            recommendations.append("Consider personal projects to demonstrate these skills.")
            recommendations.append("Online courses and certifications can help bridge the gap.")
        else:
            recommendations.append("🎉 Excellent match! You're well-qualified for this position.")
            recommendations.append("Highlight your matching skills prominently in your application.")
            recommendations.append("Prepare to discuss your experience with these technologies.")
        
        if extra_skills and len(extra_skills) > 0:
            recommendations.append(f"💡 You have {len(extra_skills)} additional valuable skills not listed in requirements.")
        
        # Create detailed response
        response = {
            "status": "success",
            "resume_filename": resume.filename,
            "analysis": {
                "total_job_requirements": len(job_skills),
                "skills_matched": len(matched_skills),
                "skills_missing": len(missing_skills),
                "match_percentage": match_percentage,
                "extra_skills_count": len(extra_skills)
            },
            "matched_skills": sorted(list(matched_skills)) if matched_skills else [],
            "missing_skills": sorted(list(missing_skills)) if missing_skills else [],
            "extra_skills": sorted(list(extra_skills))[:10] if extra_skills else [],  # Limit to 10
            "recommendations": recommendations,
            "summary": f"Your resume matches {match_percentage}% of the required skills for this position."
        }
        
        return response
    
    except HTTPException:
        raise
    except Exception as e:
        # Log the actual error for debugging
        import traceback
        error_details = traceback.format_exc()
        print(f"Error occurred:\n{error_details}")
        raise HTTPException(
            status_code=500, 
            detail=f"Internal server error while processing resume. Error: {str(e)}"
        )

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)