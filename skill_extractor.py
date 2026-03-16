import spacy

nlp = spacy.load("en_core_web_sm")

skills_list = [
    "python","java","javascript","sql","machine learning",
    "data analysis","docker","aws","kubernetes",
    "react","angular","node","django","flask"
]

def extract_skills(text):
    doc = nlp(text.lower())
    found_skills = []

    for token in doc:
        if token.text in skills_list:
            found_skills.append(token.text)

    return list(set(found_skills))