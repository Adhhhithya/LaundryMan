from sqlalchemy import Column, Float, Integer, String

from app.db.database import Base


class FabricProfile(Base):
    __tablename__ = "fabric_profiles"

    id = Column(Integer, primary_key=True, index=True)

    # Identification
    fabric_name = Column(String, index=True)
    confidence = Column(Float)

    # Care attributes
    wash_temp = Column(Integer)
    spin_speed = Column(Integer)
    detergent_type = Column(String)
    drying_method = Column(String)

    # Risk & notes
    risk_level = Column(String)
    notes = Column(String, nullable=True)
