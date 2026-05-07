from src.matcher import match_skills


def rank_candidates(resumes, job_description):

    results = []

    for name, text in resumes.items():

        result = match_skills(text, job_description)

        results.append({
            'candidate': name,
            'score': result['score'],
            'matched_skills': result['matched_skills'],
            'missing_skills': result['missing_skills']
        })

    results = sorted(results, key=lambda x: x['score'], reverse=True)

    return results