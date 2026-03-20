import csv
def analyze_skills(resume_levels, jd):
    known = []
    improvement = []
    missing = []

    for skill in jd:
        skill = skill.lower()

        if skill in resume_levels:
            if resume_levels[skill] == "beginner":
                improvement.append(skill)
            else:
                known.append(skill)
        else:
            missing.append(skill)

    return known, improvement, missing


def generate_roadmap(missing, improvement):
    roadmap = []

    for skill in missing:
        roadmap.append({
            "skill": skill,
            "duration": "4-6 weeks",
            "resources": ["YouTube", "Coursera"]
        })

    for skill in improvement:
        roadmap.append({
            "skill": skill,
            "duration": "1-2 weeks",
            "resources": ["Practice problems", "Mini projects"]
        })

    return roadmap


# ✅ ADD FUNCTION HERE (MOVE UP)
def skill_gap_analysis(resume_levels, jd_skills):
    known, improvement, missing = analyze_skills(resume_levels, jd_skills)
    roadmap = generate_roadmap(missing, improvement)

    return {
        "missing_skills": missing,
        "improvement_skills": improvement,
        "roadmap": roadmap
    }


# Example input
resume_levels = {
    "python": "intermediate",
    "sql": "beginner"
}

jd_skills = ["Python", "Machine Learning", "SQL", "Data Structures"]

# ✅ CALL FUNCTION AFTER DEFINING IT
result = skill_gap_analysis(resume_levels, jd_skills)

import json
print(json.dumps(result, indent=2))
def save_to_csv(result, filename="roadmap.csv"):
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        # Header
        writer.writerow(["skill", "category", "duration", "resources"])

        for item in result["roadmap"]:
            skill = item["skill"]

            if skill in result["missing_skills"]:
                category = "missing"
            else:
                category = "improvement"

            resources = "|".join(item["resources"])

            writer.writerow([skill, category, item["duration"], resources])
            import json
print(json.dumps(result, indent=2))

# ✅ ADD HERE
save_to_csv(result)