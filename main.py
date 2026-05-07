from src.parser import read_resume
from src.ranker import rank_candidates


job_description = read_resume('data/jobs/job_description.txt')


resumes = {
    'Candidate 1': read_resume('data/resumes/resume1.txt'),
    'Candidate 2': read_resume('data/resumes/resume2.txt'),
    'Candidate 3': read_resume('data/resumes/resume3.txt')
}


results = rank_candidates(resumes, job_description)


for result in results:

    print('\n=========================')
    print('Candidate:', result['candidate'])
    print('Score:', result['score'])
    print('Matched Skills:', result['matched_skills'])
    print('Missing Skills:', result['missing_skills'])