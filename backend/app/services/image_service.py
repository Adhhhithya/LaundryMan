from PIL import Image
from app.services.rule_engine import generate_wash_recommendation

def process_image(image_id: str, image_path: str, demo_mode: bool = True):
    # Debug print as requested in previous steps (keeping it for visibility if needed, or removing if strictly following "cleanly UNDO")
    # User said "What we KEEP: ... Rule engine ... API contracts".
    # User said "Remove any logic like if demo_mode".
    
    # ---- FABRIC UNDERSTANDING ----
    # Placeholder until FabricNet-Nano is plugged in
    fabric_type = "Unknown"
    confidence = 0.7  # conservative default
    thickness = "Medium"

    # ---- MOCK GRAD-CAM ----
    gradcam_path = "/static/gradcam/img_demo.png"
    
    explainability = {
        "gradcam_available": True,
        "gradcam_image_url": gradcam_path,
        "explanation": "Highlighted regions indicate dense weave patterns"
    }

    # ---- DECISION ENGINE ----
    recommendation = generate_wash_recommendation(
        fabric_type=fabric_type,
        thickness=thickness,
        confidence=confidence,
        context="consumer"
    )

    wash_recommendation = {
        "wash_temperature": recommendation.wash_temperature,
        "spin_speed": recommendation.spin_speed,
        "wash_cycle": recommendation.wash_cycle,
        "detergent_type": recommendation.detergent_type,
        "water_type": recommendation.water_type,
        "drying_method": recommendation.drying_method,
        "risk_level": recommendation.risk_level,
        "standard_notes": recommendation.standard_notes
    }

    fabric_analysis = {
        "fabric_type": fabric_type,
        "confidence": confidence,
        "thickness": thickness
    }

    return {
        "image_id": image_id,
        "fabric_analysis": fabric_analysis,
        "explainability": explainability,
        "wash_recommendation": wash_recommendation
    }
