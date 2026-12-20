from difflib import SequenceMatcher

def match_donation(donation, request):
    """Simple explainable ranking score (not a trained ML model)."""
    if donation["resource"] != request["resource"]:
        return 0
    location_score = SequenceMatcher(
        None, donation["location"].strip().lower(),
        request["location"].strip().lower()).ratio()
    quantity_score = min(donation["quantity"], request["quantity"]) / max(
        donation["quantity"], request["quantity"], 1)
    return round(0.65 * quantity_score + 0.35 * location_score, 3)
