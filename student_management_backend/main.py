from fastapi import FastAPI
from database import engine
import models
from routers.student import router as student_router

app = FastAPI(title="Student Management System API")
models.Base.metadata.create_all(bind=engine)
app.include_router(student_router)

@app.get("/")
def root():
    return {"message": "Student Management API is running"}










'''FastAPI app create cheyadam
Database tables create cheyadam
Routers connect cheyadam
Root API define cheyadam'''