import io
from extractor import extract_text_from_pdf, extract_skills
from scorer import calculate_match_score

async def analyze_resume(resume_file, job_description: str):
    # Read the uploaded resume file
    file_bytes = await resume_file.read()
    file_stream = io.BytesIO(file_bytes)
    
    # Extract text from PDF
    resume_text = extract_text_from_pdf(file_stream)
    
    # Extract skills from resume and job description
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description.lower())
    
    # Calculate match score
    score, matched, missing = calculate_match_score(resume_skills, job_skills)
    
    return {
        "match_score": score,
        "matched_skills": matched,
        "missing_skills": missing,
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "total_job_skills": len(job_skills),
        "total_matched": len(matched)
    }