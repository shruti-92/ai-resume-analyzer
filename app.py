import streamlit as st
import matplotlib.pyplot as plt

from resume_parser import extract_resume_text
from similarity import calculate_match_score
from skill_extractor import extract_skills
from ats_score import calculate_ats_score
from keyword_extractor import extract_keywords


# Page Configuration
st.set_page_config(page_title="AI Resume Analyzer", page_icon="🤖", layout="wide")

st.title("🤖 AI Resume Analyzer")
st.write("Upload your resume and compare it with a job description.")


# Upload Resume
resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

# Job Description Input
job_description = st.text_area("Paste Job Description")


if st.button("Analyze Resume"):

    if resume_file and job_description:

        # Extract resume text
        resume_text = extract_resume_text(resume_file)

        # Calculate match score
        score = calculate_match_score(resume_text, job_description)

        # Extract skills
        resume_skills = extract_skills(resume_text)
        job_skills = extract_skills(job_description)

        matched = set(resume_skills) & set(job_skills)
        missing = set(job_skills) - set(resume_skills)

        # MATCH SCORE
        st.subheader("📊 Match Score")

        st.progress(int(score))
        st.write(f"### {score}% Match")

        # SKILLS SECTION
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("✅ Matched Skills")

            if matched:
                for skill in matched:
                    st.write("•", skill)
            else:
                st.write("No matched skills found.")

        with col2:
            st.subheader("❌ Missing Skills")

            if missing:
                for skill in missing:
                    st.write("•", skill)
            else:
                st.write("No missing skills.")

        # IMPROVEMENT SUGGESTIONS
        st.subheader("💡 Resume Improvement Suggestions")

        if missing:
            for skill in missing:
                st.write(f"Add experience with **{skill.upper()}** to improve your match score.")

        if score < 50:
            st.warning("Your resume does not strongly match this job description.")

        elif score < 75:
            st.info("Your resume partially matches the job requirements.")

        else:
            st.success("Great match! Your resume fits the job description well.")

        # ATS SCORE
        ats = calculate_ats_score(resume_text, job_description)

        st.subheader("📄 ATS Resume Score")

        st.progress(ats)
        st.write(f"ATS Score: {ats}%")

        # KEYWORDS
        st.subheader("🔑 Top Resume Keywords")

        keywords = extract_keywords(resume_text)

        for word, count in keywords:
            st.write(f"{word} ({count})")

        # SKILL VISUALIZATION
        st.subheader("📈 Skill Match Visualization")

        labels = ["Matched Skills", "Missing Skills"]
        values = [len(matched), len(missing)]

        fig, ax = plt.subplots()
        ax.bar(labels, values)

        st.pyplot(fig)

    else:
        st.warning("Please upload a resume and enter a job description.")