from src.skill_extractor import extract_skills


def match_skills(resume_text, job_description):

    resume_skills = extract_skills(resume_text)

    job_skills = extract_skills(job_description)

    matched = list(set(resume_skills) & set(job_skills))

    missing = list(set(job_skills) - set(resume_skills))

    score = 0

    if len(job_skills) > 0:
        score = (len(matched) / len(job_skills)) * 100

    return {
        'matched_skills': matched,
        'missing_skills': missing,
        'score': round(score, 2)
    }