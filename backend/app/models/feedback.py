from sqlalchemy import Column, ForeignKey, Integer, String

from app.db.database import Base


class UserFeedback(Base):
    __tablename__ = "user_feedback"

    id = Column(Integer, primary_key=True, index=True)

    fabric_id = Column(Integer, ForeignKey("fabric_profiles.id"))

    outcome = Column(String)  # success | minor_issue | failure
    user_rating = Column(Integer)  # 1–5
    comment = Column(String, nullable=True)

    reward = Column(Integer)  # +1, 0, -1
