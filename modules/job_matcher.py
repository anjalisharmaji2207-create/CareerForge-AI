import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def match_jobs(resume_text: str, csv_path: str = "data/job_roles.csv"):
    df = pd.read_csv(csv_path)
    df["combined"] = df["role"] + " " + df["required_skills"] + " " + df["description"]

    documents = [resume_text] + df["combined"].tolist()
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)

    scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()
    df["match_score"] = (scores * 100).round(2)

    return df.sort_values(by="match_score", ascending=False)

def find_skill_gap(resume_text: str, required_skills_str: str):
    resume_lower = resume_text.lower()
    skills = [s.strip() for s in required_skills_str.split(",")]
    matched = [s for s in skills if s.lower() in resume_lower]
    missing = [s for s in skills if s.lower() not in resume_lower]
    return matched, missing
