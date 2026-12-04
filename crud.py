from sqlalchemy.orm import Session
import models
import schemas


def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(
        name=student.name,
        roll_no=student.roll_no,
        branch=student.branch,
        email=student.email
    )

    db.add(db_student)
    db.commit()
    db.refresh(db_student)

    return db_student


def get_students(db: Session):
    return db.query(models.Student).all()


def get_student(db: Session, student_id: int):
    return db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()


def update_student(db: Session, student_id: int, student: schemas.StudentCreate):
    db_student = get_student(db, student_id)

    if db_student:
        db_student.name = student.name
        db_student.roll_no = student.roll_no
        db_student.branch = student.branch
        db_student.email = student.email

        db.commit()
        db.refresh(db_student)

    return db_student


def delete_student(db: Session, student_id: int):
    db_student = get_student(db, student_id)

    if db_student:
        db.delete(db_student)
        db.commit()

    return db_student