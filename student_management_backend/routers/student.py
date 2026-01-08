from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
import models
from database import get_db
from schemas import StudentCreate, StudentResponse, StudentUpdate

router = APIRouter(prefix="/students", tags=["Students"])
# GET ALL STUDENTS
@router.get("/", response_model=List[StudentResponse])
def all_students(db: Session = Depends(get_db)):
    """Get all students sorted by ID."""
    return db.query(models.Student).order_by(models.Student.id.asc()).all()

# GET STUDENT BY ID
@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: str, db: Session = Depends(get_db)):
    student = (
        db.query(models.Student)
        .filter(models.Student.id == student_id)
        .first()
    )
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

# ADD NEW STUDENT
@router.post("/", response_model=StudentResponse, status_code=201)
def add_student(student: StudentCreate, db: Session = Depends(get_db)):
    """Create a new student (ID and Email must be unique)."""
    new_student = models.Student(**student.model_dump())
    db.add(new_student)
    try:
        db.commit()
        db.refresh(new_student)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Student with this ID or Email already exists",
        )
    return new_student

# REPLACE STUDENT (PUT)
@router.put("/{student_id}", response_model=StudentResponse)
def replace_student(
    student_id: str,
    student_data: StudentCreate,
    db: Session = Depends(get_db),
):
    """Replace all fields of an existing student."""
    existing = (
        db.query(models.Student)
        .filter(models.Student.id == student_id)
        .first()
    )
    if not existing:
        raise HTTPException(status_code=404, detail="Student not found")

    if student_data.id != student_id:
        raise HTTPException(status_code=400, detail="ID mismatch")

    for field, value in student_data.model_dump().items():
        setattr(existing, field, value)

    try:
        db.commit()
        db.refresh(existing)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Email already exists")
    return existing

# UPDATE STUDENT (PATCH)
@router.patch("/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: str,
    data: StudentUpdate,
    db: Session = Depends(get_db),
):
    """Update only provided fields of a student."""
    student = (
        db.query(models.Student)
        .filter(models.Student.id == student_id)
        .first()
    )
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    update_data = data.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No fields provided to update",
        )

    for field, value in update_data.items():
        setattr(student, field, value)

    try:
        db.commit()
        db.refresh(student)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Email already exists")

    return student

# DELETE STUDENT
@router.delete("/{student_id}")
def delete_student(student_id: str, db: Session = Depends(get_db)):
    """Delete a student by ID."""
    student = (
        db.query(models.Student)
        .filter(models.Student.id == student_id)
        .first()
    )
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()

    return {"message": f"Student with ID '{student_id}' deleted"}
