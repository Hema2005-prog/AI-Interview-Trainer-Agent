def extract_skills(resume_text):
    """
    Extract skills from resume text.
    Returns a list of detected skills.
    """

    skill_database = [

        "Python",
        "Java",
        "C",
        "C++",
        "SQL",
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Node.js",
        "PHP",
        "Machine Learning",
        "Deep Learning",
        "Artificial Intelligence",
        "Data Science",
        "Data Analytics",
        "Pandas",
        "NumPy",
        "TensorFlow",
        "PyTorch",
        "Scikit-learn",
        "Streamlit",
        "Git",
        "GitHub",
        "Docker",
        "Linux",
        "AWS",
        "Azure",
        "IBM Cloud",
        "Power BI",
        "Tableau",
        "Excel"
    ]

    detected_skills = []

    resume_text = resume_text.lower()

    for skill in skill_database:

        if skill.lower() in resume_text:
            detected_skills.append(skill)

    return detected_skills