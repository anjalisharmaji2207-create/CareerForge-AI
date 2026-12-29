import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

PROJECTS_DATA = [
    {
        "title": "Sentiment Analysis on Product Reviews",
        "skills": "python, nlp, machine learning, scikit-learn, pandas",
        "difficulty": "Beginner",
        "description": "Build an NLP classifier to analyze customer sentiment from text reviews.",
        "resource": "Scikit-Learn Text Feature Extraction Docs & Kaggle NLP Guide"
    },
    {
        "title": "Image Classification with CNN",
        "skills": "python, deep learning, tensorflow, pytorch, computer vision",
        "difficulty": "Intermediate",
        "description": "Train a Convolutional Neural Network to classify images into categories.",
        "resource": "TensorFlow Official Tutorials / PyTorch 60-Minute Blitz"
    },
    {
        "title": "Interactive Sales & KPI Dashboard",
        "skills": "sql, excel, power bi, data visualization, statistics, pandas",
        "difficulty": "Beginner",
        "description": "Query sales data using SQL and build an interactive business dashboard.",
        "resource": "Microsoft Power BI Learning Path & Mode SQL Tutorial"
    },
    {
        "title": "RESTful Task Manager API",
        "skills": "python, fastapi, django, flask, rest api, sql, docker",
        "difficulty": "Intermediate",
        "description": "Create a backend API with authentication, database CRUD, and Docker support.",
        "resource": "FastAPI Official Documentation & Docker Getting Started"
    },
    {
        "title": "Responsive Portfolio & Weather Web App",
        "skills": "html, css, javascript, react, responsive design, ui/ux, git",
        "difficulty": "Beginner",
        "description": "Fetch live weather API data and display it in a responsive React interface.",
        "resource": "MDN Web Docs & React Official Quick Start"
    }
]

def recommend_projects(missing_skills: list, top_n: int = 3):
    df = pd.DataFrame(PROJECTS_DATA)
    if not missing_skills:
        return df.head(top_n)

    query = " ".join(missing_skills)
    documents = [query] + df["skills"].tolist()

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)
    scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()

    df["relevance_score"] = (scores * 100).round(2)
    return df.sort_values(by="relevance_score", ascending=False).head(top_n)
