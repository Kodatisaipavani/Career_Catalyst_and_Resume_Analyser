from flask import Flask, request, jsonify
from utils.text_extraction import extract_text
from utils.skill_extractor import extract_skills, compare_skills, calculate_semantic_score
from utils.advisor import get_ai_advice
from utils.experience_analyzer import check_experience_gap, detect_user_experience

app = Flask(__name__)

@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        jd_text = request.form.get("job_description", "").strip()

        if 'resume' not in request.files:
            return jsonify({"error": "No resume file provided"}), 400

        resume_file = request.files["resume"]
        resume_text = extract_text(resume_file)

        # ---------------- SKILL ANALYSIS ----------------
        resume_skills = extract_skills(resume_text)
        jd_skills = extract_skills(jd_text)

        matched, missing = compare_skills(resume_skills, jd_skills)
        semantic_score = calculate_semantic_score(resume_skills, jd_skills)

        ats_score = semantic_score

        # ---------------- EXPERIENCE ANALYSIS ----------------
        user_experience = detect_user_experience(resume_text)
        is_gap, required_years = check_experience_gap(user_experience, jd_text)

        experience_warning = None

        if is_gap:
            experience_warning = (
                f"⚠ Experience Requirement Alert\n"
                f"You have {user_experience} years of experience.\n"
                f"This job requires {required_years}+ years."
            )
            ats_score = max(ats_score - 5, 0)

        # ---------------- AI ADVICE ----------------
        job_role = jd_text[:50] if jd_text else "Target Role"
        advice = get_ai_advice(missing, job_role)

        if experience_warning:
            advice = experience_warning + "\n\n" + advice

        # ---------------- RESPONSE ----------------
        return jsonify({
            "matched_skills": matched,
            "missing_skills": missing,
            "semantic_score": semantic_score,
            "ats_score": ats_score,
            "user_experience": user_experience,
            "required_experience": required_years,
            "experience_gap": is_gap,
            "ai_advice": advice
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)