from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.api.fabric import router as fabric_router
from app.api.feedback import router as feedback_router
from app.api.inference import router as inference_router
from app.api.image_inference import router as image_inference_router
from app.db.database import Base, engine
from app.models import fabric, feedback

app = FastAPI(title="LaundryMan API")

# Allow frontend dev server to call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files (e.g., Grad-CAM images)
app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.on_event("startup")
def startup() -> None:
    Base.metadata.create_all(bind=engine)


app.include_router(fabric_router)
app.include_router(inference_router)
app.include_router(feedback_router)
app.include_router(image_inference_router)


@app.get("/")
def root():
    return {"status": "LaundryMan backend running"}
