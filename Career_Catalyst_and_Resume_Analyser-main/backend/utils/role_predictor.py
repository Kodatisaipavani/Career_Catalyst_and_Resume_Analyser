from utils.role_database import ROLE_SKILLS

def predict_best_roles(resume_skills):
    role_scores = []

    for role, skills in ROLE_SKILLS.items():
        matched = set(resume_skills).intersection(set(skills))
        score = (len(matched) / len(skills)) * 100
        role_scores.append((role, round(score, 2)))

    # Sort by score descending
    role_scores.sort(key=lambda x: x[1], reverse=True)

    return role_scores[:3]  # Top 3 roles