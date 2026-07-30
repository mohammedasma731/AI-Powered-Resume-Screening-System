from modules.skills import extract_skills


def analyze(resume_text, job_description):
    """
    Analyze resume against the job description.

    Returns:
    - matched_skills
    - missing_skills
    """

    resume_skills = set(extract_skills(resume_text))
    jd_skills = set(extract_skills(job_description))

    matched_skills = sorted(list(resume_skills.intersection(jd_skills)))
    missing_skills = sorted(list(jd_skills.difference(resume_skills)))

    return matched_skills, missing_skills


def skill_match_percentage(resume_text, job_description):
    """
    Calculate skill match percentage based only on extracted skills.
    """

    resume_skills = set(extract_skills(resume_text))
    jd_skills = set(extract_skills(job_description))

    if len(jd_skills) == 0:
        return 0

    matched = len(resume_skills.intersection(jd_skills))

    return round((matched / len(jd_skills)) * 100, 2)