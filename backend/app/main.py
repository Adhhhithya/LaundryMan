from fastapi import FastAPI

from app.db.database import Base, engine
from app.models import fabric

app = FastAPI(title="LaundryMan API")


@app.on_event("startup")
def startup() -> None:
    Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"status": "LaundryMan backend running"}
