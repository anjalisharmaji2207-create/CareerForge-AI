SKILL_RESOURCES = {
    "python": ("Master Python syntax, data structures, OOP, and file handling.", "Official Python Tutorial / CS50P"),
    "machine learning": ("Learn supervised/unsupervised algorithms, cross-validation, and feature engineering.", "Andrew Ng ML Specialization / Scikit-Learn User Guide"),
    "deep learning": ("Understand neural networks, backpropagation, CNNs, and RNNs.", "DeepLearning.AI / Fast.ai Practical Deep Learning"),
    "tensorflow": ("Build, train, and export neural network models using Keras & TensorFlow.", "TensorFlow Core Tutorials"),
    "pytorch": ("Work with tensors, autograd, and custom neural network architectures.", "PyTorch Official Tutorials"),
    "nlp": ("Practice tokenization, TF-IDF, word embeddings, and text classification.", "Hugging Face NLP Course / NLTK Book"),
    "sql": ("Practice SELECT queries, JOINs, GROUP BY, subqueries, and indexing.", "SQLBolt / Mode Analytics SQL Tutorial"),
    "excel": ("Learn pivot tables, VLOOKUP/XLOOKUP, conditional formatting, and charts.", "Microsoft Excel Video Training"),
    "power bi": ("Connect data sources, clean data with Power Query, and design DAX measures.", "Microsoft Learn Power BI Path"),
    "pandas": ("Master DataFrames, data cleaning, merging, and group aggregations.", "Pandas 10-Minute Guide & Kaggle Pandas Course"),
    "data visualization": ("Create clear charts and storytelling visuals with Matplotlib/Seaborn.", "Kaggle Data Visualization Course"),
    "statistics": ("Review probability, distributions, hypothesis testing, and correlation.", "Khan Academy Statistics & Probability"),
    "django": ("Build full-stack web apps with Django ORM, templates, and authentication.", "Django Girls / Official Django Tutorial"),
    "flask": ("Create lightweight web routes, Jinja templates, and REST endpoints.", "Flask Mega-Tutorial"),
    "fastapi": ("Build high-speed typed APIs with automatic Swagger documentation.", "FastAPI Official Tutorial"),
    "rest api": ("Understand HTTP methods, status codes, JSON payloads, and API testing.", "Postman Learning Center"),
    "git": ("Learn version control, branching, pull requests, and GitHub workflows.", "GitHub Skills Interactive Courses"),
    "docker": ("Containerize Python apps using Dockerfiles and Docker Compose.", "Docker Official Curriculum"),
    "html": ("Structure semantic web pages, forms, and accessible layouts.", "MDN HTML Basics"),
    "css": ("Style pages using Flexbox, Grid, and mobile-first responsive rules.", "MDN CSS Layout Guide"),
    "javascript": ("Learn DOM manipulation, ES6+, async/await, and Fetch API.", "JavaScript.info"),
    "react": ("Build reusable components, state/props management, and hooks.", "React.dev Learn Guide"),
    "responsive design": ("Design layouts that adapt smoothly across mobile, tablet, and desktop.", "web.dev Responsive Design"),
    "ui/ux": ("Apply visual hierarchy, color contrast, spacing, and user-friendly flows.", "Google UX Design Fundamentals")
}

def generate_roadmap(target_role: str, missing_skills: list):
    if not missing_skills:
        return [{
            "week": "Week 1–2",
            "skill": "Portfolio & Interview Prep",
            "action": f"Build an end-to-end capstone project for {target_role} and practice mock interviews.",
            "resource": "GitHub Portfolio & LeetCode / Kaggle"
        }]

    roadmap = []
    for idx, skill in enumerate(missing_skills, start=1):
        key = skill.lower().strip()
        action, resource = SKILL_RESOURCES.get(
            key,
            (f"Learn core concepts of {skill} and build a small mini-project.", f"Official {skill} Documentation & YouTube Tutorials")
        )
        roadmap.append({
            "week": f"Week {idx * 2 - 1}–{idx * 2}",
            "skill": skill.title(),
            "action": action,
            "resource": resource
        })
    return roadmap
