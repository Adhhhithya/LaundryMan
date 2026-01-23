from fastapi import FastAPI

app = FastAPI(title="LaundryMan API")


@app.get("/")
async def root():
    return {"message": "Welcome to LaundryMan API"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
