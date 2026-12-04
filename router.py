from fastapi import APIRouter,Depends,HTTPException,Response
from sqlalchemy.orm import Session

import models
import schemas
import crud

from database import get_db

router = APIRouter()

@router.post(
    "/students",
response_model=schemas.StudentResponse, 
status_code=201,
description = "ADD a new student record."
)
def add_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    existing = db.query(models.Student).filter(
        models.Student.roll_no == student.roll_no ==  student.roll_no
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Roll number already exists")

    return crud.create_student(db, student)

@router.get("/students", response_model=list[schemas.StudentResponse],
            description = "Get all student record.")
def get_all_students(db: Session = Depends(get_db)):
    return crud.get_students(db)


@router.get("/students/{student_id}", response_model=schemas.StudentResponse,
         description = "Get a student using their ID.")
def get_student_by_id(student_id: int, db: Session = Depends(get_db)):
    student = crud.get_student(db, student_id)

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student

@router.put("/students/{student_id}", response_model=schemas.StudentResponse,
            description = "Update an existing student record.")
def update_student(student_id: int, student: schemas.StudentCreate, db: Session = Depends(get_db)):
    old_student = crud.get_student(db, student_id)

    if not old_student:
        raise HTTPException(status_code=404, detail="Student not found")

    duplicate = db.query(models.Student).filter(
        models.Student.roll_no == student.roll_no,
        models.Student.id != student_id
    ).first()

    if duplicate:
        raise HTTPException(status_code=400, detail="Roll number already exists")

    return crud.update_student(db, student_id, student)


@router.delete("/students/{student_id}", status_code=204,description = "Delete a student using their ID.")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = crud.delete_student(db, student_id)

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return Response(status_code=204)