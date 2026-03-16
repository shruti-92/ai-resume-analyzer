def calculate_ats_score(resume_text, job_description):

    score = 0

    if len(resume_text) > 1000:
        score += 20

    if "experience" in resume_text.lower():
        score += 20

    if "skills" in resume_text.lower():
        score += 20

    if "education" in resume_text.lower():
        score += 20

    if any(word in resume_text.lower() for word in job_description.lower().split()):
        score += 20

    return score