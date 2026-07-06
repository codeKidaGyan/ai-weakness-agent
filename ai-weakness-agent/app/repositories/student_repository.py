from sqlalchemy.orm import Session
from app.models.student import Student


class StudentRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, full_name: str, email: str, grade_level: str) -> Student:
        student = Student(full_name=full_name, email=email, grade_level=grade_level)
        self.db.add(student)
        self.db.commit()
        self.db.refresh(student)
        return student

    def get_by_id(self, student_id: int) -> Student | None:
        return self.db.query(Student).filter(Student.id == student_id).first()

    def get_all(self) -> list[Student]:
        return self.db.query(Student).all()