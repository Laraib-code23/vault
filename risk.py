# risk.py
SEVERITY_WEIGHT = {
    "Critical": 5,
    "High": 4,
    "Medium": 3,
    "Low": 2,
    "Informational": 1,
}

CONFIDENCE_WEIGHT = {
    "High": 1.0,
    "Medium": 0.7,
    "Low": 0.4,
}

def priority_score(finding: dict, public_facing: bool = True) -> float:
    severity = SEVERITY_WEIGHT.get(finding["severity"], 1)
    confidence = CONFIDENCE_WEIGHT.get(finding["confidence"], 0.5)
    exposure = 1.0 if public_facing else 0.6
    return round(severity * confidence * exposure, 2)