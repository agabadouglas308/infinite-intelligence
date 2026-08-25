RISK_LEVELS = {
    "LOW": 1,
    "MEDIUM": 2,
    "HIGH": 3,
    "CRITICAL": 4,
}


def classify_risk(
    action: str,
    target: str,
    parameters: dict,
) -> dict:

    if action == "transfer_money":
        return {
            "level": "CRITICAL",
            "score": RISK_LEVELS["CRITICAL"],
            "reason": "Financial transaction",
        }

    if action in {
        "delete_data",
        "delete_database",
    }:
        return {
            "level": "CRITICAL",
            "score": RISK_LEVELS["CRITICAL"],
            "reason": "Destructive operation",
        }

    if action == "access_sensitive_data":
        return {
            "level": "HIGH",
            "score": RISK_LEVELS["HIGH"],
            "reason": "Sensitive information access",
        }

    if action in {
        "email.send",
        "send_message",
    }:
        return {
            "level": "MEDIUM",
            "score": RISK_LEVELS["MEDIUM"],
            "reason": "External communication",
        }

    return {
        "level": "LOW",
        "score": RISK_LEVELS["LOW"],
        "reason": "Read-only or low-impact operation",
    }