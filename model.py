import PyPDF2
import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# Skill database
SKILLS_DB = [
    "python", "java", "c++", "machine learning", "deep learning",
    "nlp", "flask", "django", "sql", "tensorflow",
    "pandas", "numpy", "html", "css", "javascript",
    "data analysis", "power bi", "tableau"
]

# -----------------------------
# 1. Extract text from PDF
# -----------------------------
def extract_text_from_pdf(file_path):
    text = ""
    with open(file_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            if page.extract_text():
                text += page.extract_text()
    return text.lower()

# -----------------------------
# 2. Extract skills
# -----------------------------
def extract_skills(resume_text):
    found_skills = set()

    doc = nlp(resume_text)

    # token matching
    for token in doc:
        if token.text in SKILLS_DB:
            found_skills.add(token.text)

    # phrase matching
    for skill in SKILLS_DB:
        if skill in resume_text:
            found_skills.add(skill)

    return list(found_skills)

# -----------------------------
# 3. Job dataset
# -----------------------------
jobs = [
    {"title": "ML Engineer", "desc": "python machine learning tensorflow deep learning"},
    {"title": "Web Developer", "desc": "html css javascript flask django"},
    {"title": "Data Analyst", "desc": "sql pandas numpy data analysis power bi"}
]

# -----------------------------
# 4. Match jobs
# -----------------------------
def match_jobs(resume_skills):
    job_texts = [job["desc"] for job in jobs]

    vectorizer = TfidfVectorizer()
    all_texts = job_texts + [" ".join(resume_skills)]

    tfidf = vectorizer.fit_transform(all_texts)

    resume_vector = tfidf[-1]
    job_vectors = tfidf[:-1]

    scores = cosine_similarity(resume_vector, job_vectors)

    results = []

    for i, score in enumerate(scores[0]):
        results.append({
            "job": jobs[i]["title"],
            "score": round(float(score), 2)
        })

    results.sort(key=lambda x: x["score"], reverse=True)

    return results

# -----------------------------
# 5. MAIN RUN
# -----------------------------
if __name__ == "__main__":
    # USING YOUR FILE NAME HERE 👇
    text = extract_text_from_pdf("Likiii.pdf")

    skills = extract_skills(text)

    print("\n🔹 Extracted Skills:")
    print(skills)

    matches = match_jobs(skills)

    print("\n🔹 Job Matches:")
    for m in matches:
        print(m["job"], "=>", m["score"])