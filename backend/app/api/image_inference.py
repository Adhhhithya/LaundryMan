import uuid
import shutil
from fastapi import APIRouter, UploadFile, File, Form

from app.services.image_service import process_image

router = APIRouter(prefix="/infer", tags=["Image Inference"])


@router.post("/image")
async def infer_from_image(
    image: UploadFile = File(...),
    source: str = Form("upload"),
    demo_mode: str = Form("true")
):
    demo_mode = demo_mode.lower() == "true"
    image_id = f"img_{uuid.uuid4().hex[:8]}"

    import os
    os.makedirs("tmp", exist_ok=True)
    image_path = f"tmp/{image_id}.jpg"
    with open(image_path, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)

    result = process_image(
        image_id=image_id,
        image_path=image_path,
        demo_mode=demo_mode
    )

    return result