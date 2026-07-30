def generate_roadmap(found_skills, required_skills):

    missing = []

    for skill in required_skills:
        if skill not in found_skills:
            missing.append(skill)

    roadmap = []

    for i, skill in enumerate(missing):
        roadmap.append(f"Week {i+1}: Learn {skill}")

    return missing, roadmap