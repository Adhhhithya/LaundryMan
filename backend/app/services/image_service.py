from PIL import Image
from app.services.rule_engine import generate_wash_recommendation
from app.services.textilenet_service import detect_fabric
from app.services.gemini import infer_soft_attributes

def process_image(image_id: str, image_path: str, demo_mode: bool = True):
    
    # ---- FABRIC UNDERSTANDING WITH TEXTILENET ----
    fabric_result = detect_fabric(image_path)
    fabric_type = fabric_result["fabric"]
    confidence = fabric_result["confidence"]
    
    # Infer thickness and texture from Gemini
    gemini_notes = infer_soft_attributes(fabric_type, confidence)
    thickness = "Medium"  # could parse from gemini_notes if needed
    
    # ---- MOCK GRAD-CAM ----
    gradcam_path = "/static/gradcam/img_demo.png"
    
    explainability = {
        "gradcam_available": True,
        "gradcam_image_url": gradcam_path,
        "explanation": gemini_notes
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
