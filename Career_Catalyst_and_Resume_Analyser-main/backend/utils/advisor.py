# advisor.py
import re

# Skill → Learning Resources Mapping
SKILL_RESOURCES = {
    "angular": {
        "youtube": "https://www.youtube.com/watch?v=3qBXWUpoPHo",
        "certification": "https://www.udemy.com/course/the-complete-angular-course/"
    },
    "java": {
        "youtube": "https://www.youtube.com/watch?v=eIrMbAQSU34",
        "certification": "https://www.udemy.com/course/java-the-complete-java-developer-course/"
    },
    "python": {
        "youtube": "https://www.youtube.com/watch?v=_uQrJ0TkZlc",
        "certification": "https://www.coursera.org/specializations/python"
    },
    "apache": {
        "youtube": "https://www.youtube.com/watch?v=9VbC6m5sJ1A",
        "certification": "https://www.udemy.com/course/apache-web-server/"
    },
    "c": {
        "youtube": "https://www.youtube.com/watch?v=KJgsSFOSQv0",
        "certification": "https://www.udemy.com/course/c-programming-for-beginners/"
    }
}


# -------------------------------
# Detect Candidate Type
# -------------------------------
def detect_candidate_level(resume_text):
    resume_lower = resume_text.lower()

    experience_keywords = [
        "work experience",
        "professional experience",
        "employment",
        "worked at",
        "company",
        "years experience",
        "experience:"
    ]

    if any(keyword in resume_lower for keyword in experience_keywords):
        return "experienced"
    else:
        return "fresher"


# -------------------------------
# AI Skill Advice
# -------------------------------
def get_ai_advice(missing_skills, job_role):
    role = job_role.strip() if job_role else "your target role"

    if not missing_skills:
        return (
            f"🎉 Great job! Your resume already aligns well with {role}.\n\n"
            "✨ Add measurable achievements.\n"
            "✨ Highlight projects and leadership.\n"
            "✨ Keep formatting professional.\n"
        )

    advice = f"💡 Suggestions to strengthen your profile for {role}:\n\n"

    for skill in missing_skills:
        advice += f"🔹 Improve your knowledge in {skill}.\n"

        resources = SKILL_RESOURCES.get(skill.lower())

        if resources:
            advice += f"   🎥 YouTube Tutorial: {resources['youtube']}\n"
            advice += f"   🎓 Certification Course: {resources['certification']}\n"
        else:
            yt_search = f"https://www.youtube.com/results?search_query={skill}+tutorial"
            cert_search = f"https://www.coursera.org/search?query={skill}"

            advice += f"   🎥 YouTube Tutorial: {yt_search}\n"
            advice += f"   🎓 Certification Search: {cert_search}\n"

        advice += f"   💼 Build a small project using {skill}.\n"
        advice += f"   📝 Add practical examples in your resume.\n\n"

    advice += (
        "📌 Additional Resume Tips:\n"
        "• Quantify achievements.\n"
        "• Use action verbs.\n"
        "• Tailor resume to each job.\n"
    )

    return advice


# -------------------------------
# Experience Gap Analysis
# -------------------------------
def check_experience_gap(resume_text, jd_text):
    jd_lower = jd_text.lower()

    # Detect candidate level
    candidate_level = detect_candidate_level(resume_text)

    # Check if JD requires experience (like 2+ years, 3 years etc.)
    experience_pattern = r"\d+\s*(\+|-)?\s*\d*\s*years?"
    jd_requires_experience = re.search(experience_pattern, jd_lower)

    # ---------------------------
    # Case 1: Fresher applying for experienced job
    # ---------------------------
    if jd_requires_experience and candidate_level == "fresher":
        return (
            "⚠️ Experience Requirement Alert\n\n"
            "🧑‍🎓 You are detected as a FRESHER.\n"
            "📌 This job requires prior experience.\n\n"
            "💡 How to apply smartly as a fresher:\n"
            "• Highlight strong academic projects.\n"
            "• Add internships (if any).\n"
            "• Showcase certifications.\n"
            "• Emphasize technical skills strongly.\n"
            "• Mention willingness to learn quickly.\n"
        )

    # ---------------------------
    # Case 2: Experienced candidate
    # ---------------------------
    if jd_requires_experience and candidate_level == "experienced":
        return (
            "✅ You are detected as an EXPERIENCED candidate.\n"
            "Make sure your resume clearly mentions:\n"
            "• Total years of experience\n"
            "• Company names\n"
            "• Key achievements\n"
            "• Impact in previous roles\n"
        )

    return None