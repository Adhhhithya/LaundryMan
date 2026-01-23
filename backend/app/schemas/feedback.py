from typing import Optional

from pydantic import BaseModel


class FeedbackCreate(BaseModel):
    fabric_id: int
    outcome: str  # success | minor_issue | failure
    user_rating: int
    comment: Optional[str] = None
