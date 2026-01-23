from fastapi import APIRouter

from app.schemas.inference import InferenceRequest
from app.services.ml_service import run_inference


router = APIRouter(prefix="/infer", tags=["Inference"])


@router.post("/")
def infer_fabric(payload: InferenceRequest):
    return run_inference(payload.image_path)
