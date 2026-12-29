import streamlit as st
from pypdf import PdfReader
from modules.job_matcher import match_jobs, find_skill_gap

st.set_page_config(page_title="CareerForge AI", page_icon="🚀", layout="wide")

st.title("🚀 CareerForge AI")
st.subheader("One Platform. Multiple AI Capabilities. Smarter Career Decisions.")

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Select Module",
    ["Resume & Job Matcher", "Career Roadmap (Coming Soon)", "Interview Coach (Coming Soon)"]
)

if page == "Resume & Job Matcher":
    st.header("📄 Resume Analyzer & Job Role Matcher")
    uploaded_file = st.file_uploader("Upload your Resume (PDF)", type=["pdf"])
    manual_text = st.text_area("Or paste your resume / skills text here:", height=150)

    resume_text = ""
    if uploaded_file is not None:
        reader = PdfReader(uploaded_file)
        for page_obj in reader.pages:
            resume_text += page_obj.extract_text() or ""
    elif manual_text.strip():
        resume_text = manual_text

    if st.button("Analyze & Match Roles"):
        if resume_text.strip():
            results = match_jobs(resume_text)
            st.subheader("🎯 Top Recommended Job Roles")
            st.dataframe(results[["role", "match_score", "required_skills"]], use_container_width=True)

            top_role = results.iloc[0]
            matched, missing = find_skill_gap(resume_text, top_role["required_skills"])

            st.subheader(f"🔍 Skill Gap Analysis for {top_role['role']}")
            col1, col2 = st.columns(2)
            with col1:
                st.success(f"**Matched Skills:** {', '.join(matched) if matched else 'None detected'}")
            with col2:
                st.warning(f"**Missing Skills to Learn:** {', '.join(missing) if missing else 'All core skills matched!'}")
        else:
            st.error("Please upload a PDF resume or paste your text first.")
else:
    st.info("This module is under active development in Phase 2.")
