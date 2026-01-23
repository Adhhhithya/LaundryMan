from app.services.vision_adapter import analyze_fabric


def run_inference(image_path: str):
    return analyze_fabric(image_path)
