from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.schemas.student import StudentCreate, StudentResponse
from app.repositories.student_repository import StudentRepository

router = APIRouter(prefix="/students", tags=["Students"])


@router.post("/", response_model=StudentResponse)
def create_student(payload: StudentCreate, db: Session = Depends(get_db)):
    repo = StudentRepository(db)
    student = repo.create(
        full_name=payload.full_name,
        email=payload.email,
        grade_level=payload.grade_level,
    )
    return student


@router.get("/", response_model=list[StudentResponse])
def list_students(db: Session = Depends(get_db)):
    repo = StudentRepository(db)
    return repo.get_all()


@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    repo = StudentRepository(db)
    student = repo.get_by_id(student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student