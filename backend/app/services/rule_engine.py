# backend/app/services/rule_engine.py

from dataclasses import dataclass
from typing import Dict, List


# -----------------------------
# Data Models
# -----------------------------

@dataclass
class WashRecommendation:
    wash_temperature: int
    spin_speed: int
    wash_cycle: str
    detergent_type: str
    water_type: str
    drying_method: str
    risk_level: str
    standard_notes: List[str]


# -----------------------------
# Base Rule Tables
# -----------------------------

CONSUMER_RULES = {
    "Cotton":        dict(temp=40, spin=800, cycle="Medium", detergent="Mild", water="Normal", drying="Air", base_risk=0),
    "Denim":         dict(temp=40, spin=900, cycle="Heavy", detergent="Mild", water="Normal", drying="Air", base_risk=0),
    "Polyester":     dict(temp=40, spin=800, cycle="Medium", detergent="Neutral", water="Normal", drying="Air", base_risk=0),
    "Linen":         dict(temp=30, spin=700, cycle="Gentle", detergent="Mild", water="Normal", drying="Air", base_risk=1),
    "Knit":          dict(temp=30, spin=600, cycle="Gentle", detergent="Mild", water="Normal", drying="Air", base_risk=1),
    "Wool":          dict(temp=30, spin=400, cycle="Delicate", detergent="Wool-Safe", water="Normal", drying="Flat", base_risk=2),
    "Silk":          dict(temp=20, spin=300, cycle="Delicate", detergent="Silk-Safe", water="Normal", drying="Flat", base_risk=2),
    "Unknown":       dict(temp=30, spin=600, cycle="Gentle", detergent="Mild", water="Normal", drying="Air", base_risk=1),
}

INDUSTRIAL_RULES = {
    "Cotton":    dict(temp=60, spin=1000, cycle="Industrial", detergent="Neutral Industrial", water="Normal", drying="Tumble", base_risk=0),
    "Denim":     dict(temp=60, spin=1100, cycle="Heavy Industrial", detergent="Neutral", water="Normal", drying="Tumble", base_risk=0),
    "Polyester": dict(temp=60, spin=1000, cycle="Industrial", detergent="Neutral", water="Normal", drying="Tumble", base_risk=0),
    "Linen":     dict(temp=40, spin=800, cycle="Medium", detergent="Neutral", water="Normal", drying="Line", base_risk=1),
    "Knit":      dict(temp=40, spin=700, cycle="Gentle Industrial", detergent="Mild", water="Normal", drying="Line", base_risk=1),
    "Wool":      dict(temp=30, spin=400, cycle="Delicate", detergent="Wool-Safe", water="Normal", drying="Flat", base_risk=2),
}

# -----------------------------
# Helpers
# -----------------------------

def downgrade_cycle(cycle: str) -> str:
    order = ["Heavy", "Industrial", "Medium", "Gentle", "Delicate"]
    if cycle in order and order.index(cycle) < len(order) - 1:
        return order[order.index(cycle) + 1]
    return cycle


def risk_label(score: int) -> str:
    if score <= 1:
        return "Low"
    if score == 2:
        return "Medium"
    return "High"


# -----------------------------
# Rule Engine Core
# -----------------------------

def generate_wash_recommendation(
    fabric_type: str,
    thickness: str,
    confidence: float,
    context: str = "consumer"
) -> WashRecommendation:

    notes = []

    # Select rule table
    if context == "industrial":
        ruleset = INDUSTRIAL_RULES
        notes.append("ISO 15797 industrial laundering logic applied")
    else:
        ruleset = CONSUMER_RULES
        notes.append("Consumer laundry safety logic applied")

    rules = ruleset.get(fabric_type, CONSUMER_RULES["Unknown"]).copy()
    risk_score = rules.pop("base_risk")

    # Confidence-based safety override
    if confidence < 0.75:
        rules["cycle"] = downgrade_cycle(rules["cycle"])
        risk_score += 1
        notes.append("Conservative cycle chosen due to low AI confidence")

    # Thickness modifiers
    if thickness == "Thin":
        rules["spin"] -= 100
        notes.append("Spin reduced for thin fabric")
    elif thickness == "Thick":
        notes.append("Extended wash duration recommended for thick fabric")

    # Cleanroom override (future-ready)
    if context == "cleanroom":
        rules["spin"] -= 200
        rules["water"] = "Soft / Filtered"
        notes.append("Cleanroom laundry constraints applied")

    # Final risk calculation
    risk_level = risk_label(risk_score)

    return WashRecommendation(
        wash_temperature=rules["temp"],
        spin_speed=max(rules["spin"], 300),
        wash_cycle=rules["cycle"],
        detergent_type=rules["detergent"],
        water_type=rules["water"],
        drying_method=rules["drying"],
        risk_level=risk_level,
        standard_notes=notes
    )
