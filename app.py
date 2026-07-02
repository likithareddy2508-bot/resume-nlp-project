from flask import Flask, request, render_template
from model import extract_text_from_pdf, extract_skills, match_jobs

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    file = request.files["resume"]
    file_path = "uploaded_resume.pdf"
    file.save(file_path)

    text = extract_text_from_pdf(file_path)
    skills = extract_skills(text)
    matches = match_jobs(skills)

    skill_scores = [{"name": s, "score": min(100, len(s)*15)} for s in skills]

    return render_template("index.html", skills=skill_scores, matches=matches)

if __name__ == "__main__":
    app.run(debug=True)