CRITICAL_RISK_LEVELS = {
    "HIGH",
    "CRITICAL",
}


def requires_human_approval(
    risk_level: str,
    action: str,
) -> bool:

    if risk_level in CRITICAL_RISK_LEVELS:
        return True

    if action in {
        "transfer_money",
        "access_sensitive_data",
        "delete_data",
        "delete_database",
    }:
        return True

    return False