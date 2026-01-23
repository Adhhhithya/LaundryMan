from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.models.fabric import FabricProfile
from app.schemas.fabric import FabricCreate, FabricResponse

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
