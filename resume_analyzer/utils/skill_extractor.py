def load_skills(skill_file):
    with open(skill_file, "r") as f:
        skills = [line.strip().lower() for line in f.readlines()]

    return skills
def extract_skills_from_text(text, skills_db):
    text = text.lower()

    extracted_skills = []

    for skill in skills_db:
        if skill in text:
            extracted_skills.append(skill)

    return extracted_skills