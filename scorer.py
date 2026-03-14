def calculate_match_score(resume_skills, job_skills):
    if not job_skills:
        return 0, [], []
    
    resume_set = set([s.lower() for s in resume_skills])
    job_set = set([s.lower() for s in job_skills])
    
    matched = list(resume_set.intersection(job_set))
    missing = list(job_set.difference(resume_set))
    
    score = round((len(matched) / len(job_set)) * 100, 2)
    
    return score, matched, missing
