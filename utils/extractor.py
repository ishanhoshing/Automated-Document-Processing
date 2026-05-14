import re

def extract_fields(ocr_results):
    text_blocks = [line[1][0] for line in ocr_results]
    dealer = ""
    model = ""
    hp = None
    cost = None

    for text in text_blocks:
        if "dealer" in text.lower():
            dealer = text
        if "model" in text.lower():
            model = text
        hp_match = re.search(r'(\d+)\s*HP', text)
        if hp_match:
            hp = int(hp_match.group(1))
        cost_match = re.search(r'(\d{4,})', text)
        if cost_match:
            cost = int(cost_match.group(1))

    return {
        "dealer_name": dealer,
        "model_name": model,
        "horse_power": hp,
        "asset_cost": cost
    }
