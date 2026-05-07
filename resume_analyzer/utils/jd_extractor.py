def match_skills(resume_skills, jd_text, skills_db):
    jd_text = jd_text.lower()

    jd_skills = []

    for skill in skills_db:
        if skill in jd_text:
            jd_skills.append(skill)

    matched_skills = []
    missing_skills = []

    for skill in jd_skills:
        if skill in resume_skills:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    if len(jd_skills) == 0:
        match_percentage = 0
    else:
        match_percentage = (len(matched_skills) / len(jd_skills)) * 100

    return matched_skills, missing_skills, round(match_percentage, 2)