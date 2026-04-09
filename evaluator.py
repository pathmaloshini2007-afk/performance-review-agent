def evaluate(text):
    text = text.lower()

    scores = {
        "communication": 7,
        "teamwork": 7,
        "productivity": 7
    }

    if "communicat" in text:
        scores["communication"] += 2

    if "team" in text or "support" in text:
        scores["teamwork"] += 2

    if "hardworking" in text or "completed" in text:
        scores["productivity"] += 2

    strengths = []
    improvements = []

    if scores["teamwork"] >= 8:
        strengths.append("Strong team collaboration")

    if scores["communication"] >= 8:
        strengths.append("Effective communication")

    if "time" in text:
        improvements.append("Improve time management")

    return scores, strengths, improvements
