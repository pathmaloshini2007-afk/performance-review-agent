from evaluator import evaluate
from bias_checker import remove_bias


def generate_ai_summary(feedback):
    feedback = feedback.lower()

    if "excellent" in feedback or "good" in feedback:
        return "The employee demonstrates strong performance."

    elif "improve" in feedback or "slow" in feedback:
        return "The employee has areas that require improvement."

    elif "team" in feedback:
        return "The employee works well in a team environment."

    else:
        return "The employee shows balanced performance with growth potential."


def run_agent(name, self_r, manager_r, peer_r):
    feedback = self_r + " " + manager_r + " " + peer_r

    clean_text = remove_bias(feedback)
    
    scores, strengths, improvements = evaluate(clean_text)

    ai_summary = generate_ai_summary(clean_text)

    report = f"""
Employee: {name}

Summary:
{ai_summary}

Scores:
Communication: {scores['communication']}/10
Teamwork: {scores['teamwork']}/10
Productivity: {scores['productivity']}/10

Strengths:
{', '.join(strengths)}

Areas of Improvement:
{', '.join(improvements)}

Goals:
- Improve productivity
- Learn advanced skills
"""

    return report, scores