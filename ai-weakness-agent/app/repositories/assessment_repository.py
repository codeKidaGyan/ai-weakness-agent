from sqlalchemy.orm import Session
from app.models.assessment import Assessment


class AssessmentRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, **kwargs) -> Assessment:
        assessment = Assessment(**kwargs)
        self.db.add(assessment)
        self.db.commit()
        self.db.refresh(assessment)
        return assessment

    def get_by_student(self, student_id: int) -> list[Assessment]:
        return (
            self.db.query(Assessment)
            .filter(Assessment.student_id == student_id)
            .order_by(Assessment.taken_at.asc())
            .all()
        )