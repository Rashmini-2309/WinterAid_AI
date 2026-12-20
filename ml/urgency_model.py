def classify_urgency(requested_quantity, beneficiaries):
    """Transparent rule-based baseline, not a trained ML classifier."""
    if beneficiaries <= 0:
        return "Unknown"
    ratio = requested_quantity / beneficiaries
    if beneficiaries >= 100 and ratio < 0.7:
        return "High"
    if beneficiaries >= 40 or ratio < 1:
        return "Medium"
    return "Low"
