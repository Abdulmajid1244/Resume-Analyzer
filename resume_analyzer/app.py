from flask import Flask, render_template, request
import os
from utils.parser import extract_text_from_pdf
from utils.skill_extractor import load_skills, extract_skills_from_text
from utils.jd_extractor import match_skills
from utils.scorer import compute_resume_score
from utils.ai_suggester import generate_resume_suggestions

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
SKILL_DB_PATH = "data/skills_db.txt"
skills_db = load_skills(SKILL_DB_PATH)


score_breakdown={}

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route("/", methods=["GET", "POST"])
def index():
    extracted_text = ""
    skills=[]
    jd_text = ""
    matched_skills = []
    missing_skills = []
    match_percentage = 0
    resume_score = 0
    score_breakdown={}
    ai_suggestions = ""
    files=[]
    if request.method == "POST":

     files = request.files.getlist("resume")
     jd_text = request.form["jd"]

    all_results = []

    for file in files:

        if file and file.filename.endswith(".pdf"):

            file_path = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(file_path)

            extracted_text = extract_text_from_pdf(file_path)

            skills = extract_skills_from_text(extracted_text, skills_db)

            matched_skills, missing_skills, match_percentage = match_skills(
                skills,
                jd_text,
                skills_db
            )

            resume_score, score_breakdown = compute_resume_score(
                match_percentage,
                extracted_text
            )
            Rank={}
            Rank[file.filename]=resume_score

            # ai_suggestions = generate_resume_suggestions(
            #     extracted_text,
            #     missing_skills
            # )

            all_results.append({
                "filename": file.filename,
                "skills": skills,
                "matched_skills": matched_skills,
                "missing_skills": missing_skills,
                "match_percentage": match_percentage,
                "resume_score": resume_score,
                "score_breakdown": score_breakdown,
                # "ai_suggestions": ai_suggestions
                "Rank":Rank
            })

    return render_template(
        "index.html",
        results=all_results
    )

if __name__ == "__main__":
    app.run(debug=True)