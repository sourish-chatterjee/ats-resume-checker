SCORE_DEDUCTIONS = {
    "text_extraction_failure": 40,
    "multi_column": 25,
    "table": 20,
    "image": 15,
}

def compute_score(issues):
    base = 100
    for issue in issues:
        base -= SCORE_DEDUCTIONS.get(issue["type"], 0)
    return max(0, base)

def band_from_score(score):
    if score >= 80:
        return "Low Risk"
    elif score >= 60:
        return "Needs Improvement"
    else:
        return "High Risk"

CLEAN_PASS_DISCLAIMER = (
    "No formatting risks found by our checks — this doesn't guarantee every ATS will parse it perfectly, "
    "but the common issues we can detect aren't present."
)