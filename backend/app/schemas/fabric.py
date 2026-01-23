from typing import Optional

from pydantic import BaseModel


class FabricBase(BaseModel):
    fabric_name: str
    confidence: float
    wash_temp: int
    spin_speed: int
    detergent_type: str
    drying_method: str
    risk_level: str
    notes: Optional[str] = None


class FabricCreate(FabricBase):
    pass


class FabricResponse(FabricBase):
    id: int

    class Config:
        from_attributes = True
