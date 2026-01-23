import random
from typing import Dict


def predict_fabric(image_path: str) -> Dict:
    """
    TEMP inference stub.
    Later replaced by PyTorch model.
    """

    # Mock prediction (for pipeline testing)
    fabrics = ["Cotton", "Silk", "Denim", "Wool"]
    fabric = random.choice(fabrics)

    return {
        "fabric_name": fabric,
        "confidence": round(random.uniform(0.75, 0.98), 2),
        "wash_temp": 40 if fabric != "Silk" else 30,
        "spin_speed": 800 if fabric != "Silk" else 400,
        "detergent_type": "mild",
        "drying_method": "air",
        "risk_level": "low" if fabric == "Cotton" else "medium",
        "notes": "Auto-generated recommendation",
    }
