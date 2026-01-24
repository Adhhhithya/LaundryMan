from typing import List

from fastapi import APIRouter, Depends, UploadFile, File, Form
from sqlalchemy.orm import Session
import uuid
import shutil
import os

from app.api.deps import get_db
from app.models.fabric import FabricProfile
from app.schemas.fabric import FabricCreate, FabricResponse
from app.services.textilenet_service import detect_fabric
from app.services.gemini import infer_soft_attributes
from app.services.rule_engine import generate_wash_recommendation

router = APIRouter(prefix="/fabrics", tags=["Fabrics"])


@router.post("/", response_model=FabricResponse)
def create_fabric(
    fabric: FabricCreate,
    db: Session = Depends(get_db),
):
    db_fabric = FabricProfile(**fabric.dict())
    db.add(db_fabric)
    db.commit()
    db.refresh(db_fabric)
    return db_fabric


@router.get("/", response_model=List[FabricResponse])
def list_fabrics(db: Session = Depends(get_db)):
    return db.query(FabricProfile).all()


@router.post("/detect-from-image")
async def detect_fabric_from_upload(
    image: UploadFile = File(...),
):
    """
    Upload an image and detect fabric type using TextileNet.
    Returns fabric type, confidence, and care recommendations.
    """
    os.makedirs("tmp", exist_ok=True)
    image_id = f"fabric_{uuid.uuid4().hex[:8]}"
    image_path = f"tmp/{image_id}.jpg"

    with open(image_path, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)

    # TextileNet inference
    fabric_result = detect_fabric(image_path)

    # Gemini soft attributes (optional if API key missing)
    explanation = infer_soft_attributes(
        fabric_result["fabric"],
        fabric_result["confidence"]
    )

    # Rule engine for care instructions
    care_rec = generate_wash_recommendation(
        fabric_type=fabric_result["fabric"],
        thickness="medium",  # could be parsed from Gemini if needed
        confidence=fabric_result["confidence"],
        context="consumer"
    )

    return {
        "fabric": fabric_result["fabric"],
        "confidence": fabric_result["confidence"],
        "gemini_notes": explanation,
        "wash_recommendation": {
            "temperature": care_rec.wash_temperature,
            "spin_speed": care_rec.spin_speed,
            "cycle": care_rec.wash_cycle,
            "detergent": care_rec.detergent_type,
            "water_type": care_rec.water_type,
            "drying_method": care_rec.drying_method,
            "risk_level": care_rec.risk_level,
            "notes": care_rec.standard_notes
        }
    }
