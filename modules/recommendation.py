def recommendation(score):

    if score >= 85:
        return "🟢 Highly Recommended"

    elif score >= 70:
        return "🟡 Recommended"

    elif score >= 50:
        return "🟠 Consider After Skill Improvement"

    else:
        return "🔴 Not Recommended"