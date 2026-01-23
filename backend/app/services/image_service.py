def process_image(image_id: str, image_path: str, demo_mode: bool = True):
    # ---- MOCK FABRIC UNDERSTANDING ----
    fabric_analysis = {
        "fabric_type": "Cotton",
        "confidence": 0.92,
        "thickness": "Medium"
    }

    # ---- MOCK GRAD-CAM ----
    gradcam_path = "/static/gradcam/img_demo.png"

    # NOTE: You can place a dummy heatmap image manually for demo
    # Example: copy any png into app/static/gradcam/

    explainability = {
        "gradcam_available": True,
        "gradcam_image_url": gradcam_path,
        "explanation": "Model focused on dense weave regions"
    }

    # ---- DECISION ENGINE (RULE-BASED) ----
    wash_recommendation = {
        "wash_temperature": 40,
        "spin_speed": 800,
        "detergent_type": "Mild",
        "drying_method": "Air Dry",
        "risk_level": "Low"
    }

    return {
        "image_id": image_id,
        "fabric_analysis": fabric_analysis,
        "explainability": explainability,
        "wash_recommendation": wash_recommendation
    }
