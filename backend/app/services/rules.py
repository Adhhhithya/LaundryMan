def laundry_rules(fabric: str, thickness: str):
    rules = {
        "Wool": {
            "wash": "Cold",
            "spin": "Low",
            "detergent": "Mild",
        },
        "Cotton": {
            "wash": "Warm",
            "spin": "Medium",
            "detergent": "Regular",
        },
        "Denim": {
            "wash": "Cold",
            "spin": "Medium",
            "detergent": "Color-safe",
        },
        "Polyester": {
            "wash": "Warm",
            "spin": "Medium",
            "detergent": "Regular",
        },
    }
    return rules.get(fabric, {"wash": "Cold", "spin": "Low", "detergent": "Mild"})
