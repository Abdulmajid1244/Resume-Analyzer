def compute_resume_score(match_percentage, extracted_text):

    breakdown = {}

    score = 0

    # Skill Match (50%)
    skill_score = match_percentage * 0.5
    breakdown["Skill Match"] = round(skill_score, 2)
    score += skill_score

    text_lower = extracted_text.lower()

    # Section Completeness (30%)
    section_score = 0

    if "skills" in text_lower:
        section_score += 10
    if "education" in text_lower:
        section_score += 10
    if "experience" in text_lower:
        section_score += 10
    if "projects" in text_lower:
        section_score += 10

    completeness_score = section_score * 0.75
    breakdown["Section Completeness"] = round(completeness_score, 2)
    score += completeness_score

    # Keyword Density (20%)
    word_count = len(extracted_text.split())

    density_score = 0

    if word_count > 300:
        density_score = 20
    elif word_count > 150:
        density_score = 10

    breakdown["Keyword Density"] = density_score
    score += density_score

    final_score = round(min(score, 100), 2)
    if final_score >= 75:
        decision = "Shortlist"
    elif final_score >= 65:
         decision = "Review"
    else:
        decision = "Reject"
    breakdown["Shortlist"]=decision
    return final_score, breakdown