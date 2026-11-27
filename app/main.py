from fastapi import FastAPI

from app.routes.tasks import router as tasks_router


app = FastAPI(
    title="TaskFlow API",
    description="A beginner-friendly Task Management API",
    version="0.1.0"
)


@app.get("/")
def home():
    return {"message": "Welcome to TaskFlow API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


app.include_router(tasks_router)