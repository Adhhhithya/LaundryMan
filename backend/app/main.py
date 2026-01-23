from fastapi import FastAPI

from app.api.fabric import router as fabric_router
from app.api.feedback import router as feedback_router
from app.api.inference import router as inference_router
from app.db.database import Base, engine
from app.models import fabric, feedback

app = FastAPI(title="LaundryMan API")


@app.on_event("startup")
def startup() -> None:
    Base.metadata.create_all(bind=engine)


app.include_router(fabric_router)
app.include_router(inference_router)
app.include_router(feedback_router)


@app.get("/")
def root():
    return {"status": "LaundryMan backend running"}
