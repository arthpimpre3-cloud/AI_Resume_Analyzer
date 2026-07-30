import streamlit as st

from resume_parser import extract_text
from text_cleaner import clean_text
from skill_extractor import extract_skills
from job_matcher import match_jobs
from roadmap_generator import generate_roadmap

st.set_page_config(page_title="AI Resume Analyzer")

st.title("AI Resume Analyzer and Job Recommendation System")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

if uploaded_file:

    text = extract_text(uploaded_file)

    clean = clean_text(text)

    skills = extract_skills(clean)

    st.subheader("Skills Found")

    st.success(f"{len(skills)} Skills Found")

    for skill in skills:
        st.write("✅", skill)

    results = match_jobs(clean)

    st.subheader("Recommended Roles")

    st.dataframe(results)

    role = st.selectbox(
        "Select Target Role",
        results["Role"]
    )

    required = results.loc[
        results["Role"] == role,
        "Skills"
    ].values[0].split(",")

    missing, roadmap = generate_roadmap(
        skills,
        required
    )

    st.subheader("Missing Skills")

    if missing:
        for skill in missing:
            st.write("❌", skill)
    else:
        st.success("No missing skills!")

    st.subheader("Learning Roadmap")

    for week in roadmap:
        st.write(week)