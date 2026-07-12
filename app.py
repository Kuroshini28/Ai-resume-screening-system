import streamlit as st

from parser import extract_resume_text
from similarity import calculate_similarity
from skills import extract_skills

# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

# ---------------------------------------------------
# Title
# ---------------------------------------------------

st.title("📄 AI Resume Screening System")

st.write(
    "Upload a Resume and compare it with the Job Description using Machine Learning."
)

# ---------------------------------------------------
# Sidebar
# ---------------------------------------------------

st.sidebar.title("About")

st.sidebar.info(
    """
AI Resume Screening System

Algorithms Used:

✔ TF-IDF
✔ Cosine Similarity
✔ Skill Matching
"""
)

# ---------------------------------------------------
# Job Description
# ---------------------------------------------------

st.header("Step 1 : Enter Job Description")

job_description = st.text_area(
    "Paste Job Description",
    height=200
)

# ---------------------------------------------------
# Upload Resume
# ---------------------------------------------------

st.header("Step 2 : Upload Resume")

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

# ---------------------------------------------------
# Analyze Button
# ---------------------------------------------------

analyze = st.button("Analyze Resume")

# ---------------------------------------------------
# Analyze Resume
# ---------------------------------------------------

if analyze:

    if uploaded_file is None:

        st.error("Please upload a Resume.")

    elif job_description.strip() == "":

        st.error("Please enter Job Description.")

    else:

        with st.spinner("Analyzing Resume..."):

            # Extract Resume Text
            resume_text = extract_resume_text(uploaded_file)

            # Calculate Similarity
            similarity_score = calculate_similarity(
                resume_text,
                job_description
            )

            # Extract Skills
            resume_skills = extract_skills(resume_text)

            required_skills = extract_skills(job_description)

            # Missing Skills
            missing_skills = list(
                set(required_skills) - set(resume_skills)
            )

            # Matched Skills
            matched_skills = list(
                set(required_skills) & set(resume_skills)
            )

            # Skill Match Percentage
            if len(required_skills) > 0:

                skill_match = (
                    len(matched_skills)
                    / len(required_skills)
                ) * 100

            else:

                skill_match = 0

            # ATS Score
            ats_score = (
                similarity_score * 0.6
                +
                skill_match * 0.4
            )

        # ---------------------------------------------------
        # OUTPUT
        # ---------------------------------------------------

        st.success("Analysis Completed Successfully!")

        st.divider()

        st.subheader("Match Score")

        st.metric(
            "Resume Match",
            f"{similarity_score}%"
        )

        st.progress(int(similarity_score))

        st.divider()

        st.subheader("Skills Found")

        if resume_skills:

            st.success(", ".join(sorted(resume_skills)))

        else:

            st.warning("No skills detected.")

        st.divider()

        st.subheader("Matched Skills")

        if matched_skills:

            st.success(", ".join(sorted(matched_skills)))

        else:

            st.error("No matching skills found.")

        st.divider()

        st.subheader("Missing Skills")

        if missing_skills:

            st.error(", ".join(sorted(missing_skills)))

        else:

            st.success("No Missing Skills")

        st.divider()

        st.subheader("ATS Score")

        st.metric(
            "ATS Score",
            f"{round(ats_score,2)}%"
        )

        st.divider()

        st.subheader("Candidate Status")

        if ats_score >= 85:

            st.success("⭐⭐⭐⭐⭐ Excellent Candidate")

        elif ats_score >= 70:

            st.success("⭐⭐⭐⭐ Good Candidate")

        elif ats_score >= 50:

            st.warning("⭐⭐⭐ Average Candidate")

        else:

            st.error("❌ Candidate Not Suitable")

        st.divider()

        st.subheader("Resume Preview")

        st.text_area(
            "Extracted Resume Text",
            resume_text,
            height=250
        )