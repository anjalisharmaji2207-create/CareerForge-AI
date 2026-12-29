# 🚀 CareerForge-AI

An intelligent career development platform powered by **Machine Learning** and **Natural Language Processing (NLP)** to help students analyze resumes, identify skill gaps, match job opportunities, and make data-driven career decisions.

> *One Platform. Multiple AI Capabilities. Smarter Career Decisions.*

---

## ✨ Key Features (Phase 1 MVP)
- **📄 Resume Analyzer:** Extracts text directly from uploaded PDF resumes or manual skill inputs.
- **🎯 ML/NLP Job Role Matcher:** Uses **TF-IDF Vectorization** and **Cosine Similarity** to calculate match scores against real-world job descriptions.
- **🔍 Skill Gap Identifier:** Compares extracted resume skills with target role requirements to highlight matched and missing skills.

---

## 🛠️ Tech Stack
- **Language:** Python
- **Web Framework:** Streamlit
- **Machine Learning & NLP:** Scikit-Learn (`TfidfVectorizer`, `cosine_similarity`), Pandas
- **PDF Parsing:** PyPDF

---

## 📂 Project Structure
```text
CareerForge-AI/
├── app.py                  # Main Streamlit web application
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
├── data/
│   └── job_roles.csv       # Job roles, required skills, and descriptions dataset
└── modules/
    └── job_matcher.py      # TF-IDF job matching and skill gap logic
```

---

## ⚙️ How to Run Locally
```bash
git clone https://github.com
cd CareerForge-AI
pip install -r requirements.txt
streamlit run app.py
```

---

## 🗺️ Upcoming Roadmap (Phase 2 & 3)
- **Project & Resource Recommender:** Suggests hands-on projects and learning resources for missing skills.
- **Personalized Career Roadmap:** Generates step-by-step learning timelines.
- **ATS Score Checker & Interview Coach:** Evaluates resume formatting and generates role-specific interview questions.
