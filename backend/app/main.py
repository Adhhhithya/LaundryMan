from fastapi import FastAPI

app = FastAPI(title="LaundryMan API")


@app.get("/")
def root():
    return {"status": "LaundryMan backend running"}
