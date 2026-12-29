# 🚀 CareerForge-AI

An intelligent career development platform powered by **Machine Learning** and **Natural Language Processing (NLP)** to help students analyze resumes, identify skill gaps, match job opportunities, and generate personalized career roadmaps.

> *One Platform. Multiple AI Capabilities. Smarter Career Decisions.*

🔗 **Live Demo:** [CareerForge AI Web App](https://streamlit.app)

---

## ✨ Key Features
- **📄 Resume Analyzer:** Extracts text directly from uploaded PDF resumes or manual skill inputs.
- **🎯 ML/NLP Job Role Matcher:** Uses **TF-IDF Vectorization** and **Cosine Similarity** to calculate match scores against real-world job descriptions.
- **🔍 Skill Gap Identifier:** Compares extracted resume skills with target role requirements to highlight matched and missing skills.
- **💡 Project & Resource Recommender:** Uses content-based similarity (`TF-IDF + Cosine Similarity`) to recommend hands-on portfolio projects and learning resources for missing skills.
- **🗺️ Personalized Career Roadmap:** Generates structured week-by-week learning timelines with curated documentation and tutorials.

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
├── app.py                        # Main Streamlit web application
├── requirements.txt              # Project dependencies
├── README.md                     # Project documentation
├── data/
│   └── job_roles.csv             # Job roles, required skills, and descriptions dataset
└── modules/
    ├── job_matcher.py            # TF-IDF job matching and skill gap logic
    ├── project_recommender.py    # Content-based project & resource recommender
    └── career_roadmap.py         # Week-by-week skill roadmap generator
```

---

## ⚙️ How to Run Locally
```bash
git clone https://github.com
cd CareerForge-AI
pip install -r requirements.txt
streamlit run app.py
```
