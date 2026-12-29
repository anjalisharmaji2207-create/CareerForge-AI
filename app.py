 import streamlit as st
from pypdf import PdfReader
from modules.job_matcher import match_jobs, find_skill_gap
from modules.project_recommender import recommend_projects
from modules.career_roadmap import generate_roadmap

st.set_page_config(page_title="CareerForge AI", page_icon="🚀", layout="wide")

st.title("🚀 CareerForge AI")
st.subheader("One Platform. Multiple AI Capabilities. Smarter Career Decisions.")

if "missing_skills" not in st.session_state:
    st.session_state.missing_skills = []
if "target_role" not in st.session_state:
    st.session_state.target_role = "AI/ML Engineer"

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Select Module",
    ["Resume & Job Matcher", "Project & Resource Recommender", "Personalized Career Roadmap"]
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

            st.session_state.target_role = top_role["role"]
            st.session_state.missing_skills = missing

            st.subheader(f"🔍 Skill Gap Analysis for {top_role['role']}")
            col1, col2 = st.columns(2)
            with col1:
                st.success(f"**Matched Skills:** {', '.join(matched) if matched else 'None detected'}")
            with col2:
                st.warning(f"**Missing Skills to Learn:** {', '.join(missing) if missing else 'All core skills matched!'}")

            st.info("👉 Open **Project & Resource Recommender** or **Personalized Career Roadmap** from the sidebar (`>>` top-left) for your tailored plan!")
        else:
            st.error("Please upload a PDF resume or paste your text first.")

elif page == "Project & Resource Recommender":
    st.header("💡 Project & Learning Resource Recommender")
    custom_skills = st.text_input(
        "Target / Missing Skills (auto-filled from your resume analysis, or edit below):",
        value=", ".join(st.session_state.missing_skills)
    )
    skills_list = [s.strip() for s in custom_skills.split(",") if s.strip()]

    recs = recommend_projects(skills_list)
    for _, row in recs.iterrows():
        with st.container(border=True):
            st.subheader(f"🛠️ {row['title']} ({row['difficulty']})")
            st.write(row["description"])
            st.markdown(f"**Target Skills:** `{row['skills']}`")
            st.markdown(f"**Recommended Learning Resource:** {row['resource']}")

elif page == "Personalized Career Roadmap":
    st.header(f"🗺️ Personalized Career Roadmap: {st.session_state.target_role}")
    skills_input = st.text_input(
        "Skills to Cover (edit or add skills separated by commas):",
        value=", ".join(st.session_state.missing_skills)
    )
    skills_list = [s.strip() for s in skills_input.split(",") if s.strip()]

    roadmap = generate_roadmap(st.session_state.target_role, skills_list)
    for step in roadmap:
        with st.container(border=True):
            st.markdown(f"### 📅 {step['week']}: **{step['skill']}**")
            st.write(f"**Action Plan:** {step['action']}")
            st.info(f"📚 **Learning Resource:** {step['resource']}")
