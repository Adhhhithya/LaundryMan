import sys
from pathlib import Path

# Add ml directory to path (one level up from backend)
ml_path = Path(__file__).resolve().parent.parent.parent.parent / "ml"
sys.path.insert(0, str(ml_path))

from inference.predict import predict_fabric


def run_inference(image_path: str):
    return predict_fabric(image_path)
