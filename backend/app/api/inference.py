from fastapi import APIRouter

from app.services.ml_service import run_inference

router = APIRouter(prefix="/infer", tags=["Inference"])


@router.post("/")
def infer_fabric(image_path: str):
    prediction = run_inference(image_path)
    return prediction
