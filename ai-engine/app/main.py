from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="AI Enterprise Engine")

app.include_router(router, prefix="/api/v1")

@app.get("/health")
def health_check():
    return {"status": "ok"}
