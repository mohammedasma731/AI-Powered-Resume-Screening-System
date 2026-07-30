import re

# Master Skill List
SKILLS = [
    "Python",
    "Java",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "TensorFlow",
    "PyTorch",
    "Scikit-learn",
    "Pandas",
    "NumPy",
    "Statistics",
    "Power BI",
    "Tableau",
    "Excel",
    "Docker",
    "Kubernetes",
    "AWS",
    "Azure",
    "GCP",
    "Git",
    "Linux",
    "React",
    "Node.js",
    "HTML",
    "CSS",
    "JavaScript",
    "Flask",
    "Django",
    "Spring Boot",
    "REST API",
    "MongoDB",
    "MySQL",
    "PostgreSQL",
    "Oracle",
    "Firebase",
    "C",
    "C++",
    "C#",
    "PHP",
    "Bootstrap",
    "Tailwind CSS",
    "Data Structures",
    "Algorithms",
    "Cybersecurity",
    "Ethical Hacking",
    "Networking",
    "DevOps",
    "Jenkins",
    "Terraform",
    "CI/CD",
    "Apache Spark",
    "Hadoop",
    "NLP",
    "Computer Vision"
]

def extract_skills(text):
    """
    Extract skills from resume or job description.
    Returns a sorted list of unique skills.
    """
    text = text.lower()
    found_skills = set()

    for skill in SKILLS:
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"

        if re.search(pattern, text):
            found_skills.add(skill)

    return sorted(found_skills)