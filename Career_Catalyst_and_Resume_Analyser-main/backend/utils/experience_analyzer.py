import re


def detect_user_experience(resume_text):
    """
    Detect years of experience from resume.
    If nothing found → assume fresher (0 years).
    """
    resume_text = resume_text.lower()

    # Match patterns like '2 years', '3+ years'
    pattern = r'(\d+)\+?\s*(years|yrs)'
    match = re.search(pattern, resume_text)

    if match:
        return int(match.group(1))

    return 0


def extract_required_experience(jd_text):
    """
    Extract required years of experience from job description.
    Returns integer years (0 if none required).
    """
    jd_text = jd_text.lower()

    # Explicit fresher-friendly phrases
    if (
        "no prior experience" in jd_text
        or "no experience required" in jd_text
        or "fresher" in jd_text
        or "0 years" in jd_text
    ):
        return 0

    # Match patterns like '2 years', '3+ years', '2-3 years'
    pattern = r'(\d+)\+?\s*(years|yrs)'
    match = re.search(pattern, jd_text)

    if match:
        return int(match.group(1))

    return 0


def check_experience_gap(user_experience, jd_text):
    """
    Compare user experience with JD requirement.
    Returns:
        (is_gap: bool, required_years: int)
    """
    required_years = extract_required_experience(jd_text)

    if required_years > user_experience:
        return True, required_years

    return False, required_years