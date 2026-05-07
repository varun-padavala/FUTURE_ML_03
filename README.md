# FUTURE_ML_03
Resume / Candidate Screening System

## 📌 Project Overview
This project is an NLP-based Resume Screening & Candidate Ranking System that automatically evaluates resumes based on a given job description.

The system helps recruiters:
- screen resumes faster
- identify relevant candidates
- match skills with job requirements
- detect missing skills
- rank candidates based on job relevance

This project simulates a basic Applicant Tracking System (ATS) used in modern recruitment platforms.

---

## 🚀 Features
- Resume text preprocessing
- Skill extraction using NLP techniques
- Job description parsing
- Resume-to-job skill matching
- Candidate ranking system
- Skill gap identification
- Streamlit-based interface

---

## 🛠️ Tech Stack
- Python
- Scikit-learn
- NLTK
- spaCy
- Streamlit
- Pandas

---

## 📂 Project Structure

```bash
FUTURE_ML_03/
│
├── app/
│   └── app.py
│
├── data/
│   ├── jobs/
│   │   └── job_description.txt
│   │
│   └── resumes/
│       ├── resume1.txt
│       ├── resume2.txt
│       └── resume3.txt
│
├── notebooks/
│   └── EDA_and_training.ipynb
│
├── src/
│   ├── matcher.py
│   ├── parser.py
│   ├── preprocess.py
│   ├── ranker.py
│   └── skill_extractor.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 🧠 Workflow
1. Load resumes and job descriptions
2. Clean and preprocess text
3. Extract skills using NLP
4. Match skills with job requirements
5. Calculate candidate scores
6. Rank candidates based on relevance
7. Display missing skills and matched skills

---

## ▶️ How to Run

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run project

```bash
python main.py
```

### Run Streamlit app

```bash
python -m streamlit run app/app.py
```

---

## 📄 Example Job Description

```text
Looking for a Machine Learning Engineer with skills in Python, NLP, SQL, Pandas, Scikit-learn, TensorFlow, and Deep Learning.
```

---

## 📄 Example Output

```text
Candidate: Candidate 2
Score: 87.5

Matched Skills:
['deep learning', 'python', 'tensorflow', 'machine learning', 'pandas', 'nlp', 'scikit-learn']

Missing Skills:
['sql']
```

---

## 📌 Key Concepts Used
- NLP preprocessing
- Skill extraction
- Resume ranking
- Similarity scoring
- Decision-support systems

---

## 🚀 Future Improvements
- PDF resume parsing
- Resume upload functionality
- TF-IDF cosine similarity scoring
- Deep learning–based matching
- ATS dashboard visualization

---

## 👨‍💻 Author
Varun Padavala