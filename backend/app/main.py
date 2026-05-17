from fastapi import FastAPI
from app.database import engine
from app import models
from app.routers import auth, tasks, admin
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from app.exceptions import (
    http_exception_handler,
    validation_exception_handler
)

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="TaskFlow API",
    description="Task Management SaaS Backend",
    version="1.0.0"
)

app.include_router(auth.router)
app.include_router(tasks.router)
app.include_router(admin.router)

app.add_exception_handler(
    StarletteHTTPException,
    http_exception_handler
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)

@app.get("/")
def home():
    return {"message": "Welcome to TaskFlow API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/version")
def version():
    return {"version": "1.0.0"}