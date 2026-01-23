from pydantic import BaseModel


class InferenceRequest(BaseModel):
    image_path: str
