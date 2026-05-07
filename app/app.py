import streamlit as st

from src.ranker import rank_candidates


st.title('Resume Screening System')

job_description = st.text_area('Enter Job Description')

resume1 = st.text_area('Resume 1')
resume2 = st.text_area('Resume 2')
resume3 = st.text_area('Resume 3')


if st.button('Rank Candidates'):

    resumes = {
        'Candidate 1': resume1,
        'Candidate 2': resume2,
        'Candidate 3': resume3
    }

    results = rank_candidates(resumes, job_description)

    for result in results:

        st.subheader(result['candidate'])

        st.write('Score:', result['score'])

        st.write('Matched Skills:', result['matched_skills'])

        st.write('Missing Skills:', result['missing_skills'])