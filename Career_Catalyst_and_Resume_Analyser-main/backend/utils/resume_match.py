import re
from experience_analyzer import check_experience_gap


def calculate_skill_match(resume_text, jd_text):
    """
    Basic keyword matching score between resume and JD.
    """
    resume_words = set(resume_text.lower().split())
    jd_words = set(jd_text.lower().split())

    common_skills = resume_words.intersection(jd_words)

    if len(jd_words) == 0:
        return 0

    score = (len(common_skills) / len(jd_words)) * 100
    return round(score, 2)


def detect_user_experience(resume_text):
    """
    Detect years of experience from resume.
    If none found → assume fresher (0 years).
    """
    pattern = r'(\d+)\+?\s*(years|yrs)'
    match = re.search(pattern, resume_text.lower())

    if match:
        return int(match.group(1))

    return 0


def analyze_resume(resume_text, jd_text):
    """
    Main function to analyze resume against JD.
    Returns dictionary result.
    """

    # 1️⃣ Detect user experience
    user_experience = detect_user_experience(resume_text)

    # 2️⃣ Check experience gap
    is_gap, required_years = check_experience_gap(user_experience, jd_text)

    # 3️⃣ Calculate skill match
    skill_score = calculate_skill_match(resume_text, jd_text)

    # 4️⃣ Final decision logic
    if is_gap:
        experience_message = (
            f"You are detected as a FRESHER. "
            f"This job requires {required_years}+ years of experience."
        )
    else:
        experience_message = "Your experience matches the job requirement."

    return {
        "skill_score": skill_score,
        "user_experience": user_experience,
        "required_experience": required_years,
        "experience_gap": is_gap,
        "experience_message": experience_message
    }