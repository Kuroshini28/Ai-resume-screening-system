skills_database = [

    "python",
    "java",
    "c",
    "c++",
    "sql",
    "mysql",
    "mongodb",
    "html",
    "css",
    "javascript",
    "react",
    "nodejs",
    "django",
    "flask",
    "fastapi",
    "machine learning",
    "deep learning",
    "tensorflow",
    "pytorch",
    "nlp",
    "computer vision",
    "docker",
    "git",
    "github",
    "linux",
    "aws",
    "azure",
    "excel",
    "power bi",
    "data analysis",
    "pandas",
    "numpy",
    "scikit-learn"
]


def extract_skills(text):

    text = text.lower()

    found = []

    for skill in skills_database:

        if skill in text:

            found.append(skill)

    return list(set(found))