# AI Resume Analyzer and Job Recommendation System

## Project Objective
This project analyzes a candidate's resume and recommends suitable job roles using Natural Language Processing techniques.

## Features
- Upload PDF or DOCX resume
- Extract resume text
- Clean resume text
- Detect technical skills
- Match resume with job roles
- Display match score
- Show missing skills
- Generate learning roadmap

## Technologies Used
- Python
- Streamlit
- Pandas
- Scikit-learn
- PyPDF
- python-docx

## Installation

```bash
pip install -r requirements.txt
```

Run

```bash
python -m streamlit run app.py
```

## Project Structure

```
AI_Resume_Analyzer
│
├── app.py
├── resume_parser.py
├── text_cleaner.py
├── skill_extractor.py
├── job_matcher.py
├── roadmap_generator.py
├── data
├── sample_resumes
├── reports
└── requirements.txt
```