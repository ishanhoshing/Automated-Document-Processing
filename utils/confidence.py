def compute_confidence(fields):
    score = 0.0
    score += 0.2 if fields.get("dealer_name") else 0
    score += 0.2 if fields.get("model_name") else 0
    score += 0.2 if fields.get("horse_power") else 0
    score += 0.2 if fields.get("asset_cost") else 0
    score += 0.2 if fields.get("signature", {}).get("present") else 0
    return round(score, 2)
