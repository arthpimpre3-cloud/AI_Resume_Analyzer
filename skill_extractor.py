import pandas as pd

skills = pd.read_csv("data/skill_dictionary.csv")["Skill"].tolist()

def extract_skills(text):
    found = []

    for skill in skills:
        if skill.lower() in text.lower():
            found.append(skill)

    return sorted(list(set(found)))