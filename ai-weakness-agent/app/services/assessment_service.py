from sqlalchemy.orm import Session
from app.repositories.student_repository import StudentRepository
from app.repositories.assessment_repository import AssessmentRepository
from app.repositories.concept_repository import ConceptRepository
from app.core.errors import NotFoundError


class AssessmentService:
    def __init__(self, db: Session):
        self.student_repo = StudentRepository(db)
        self.assessment_repo = AssessmentRepository(db)
        self.concept_repo = ConceptRepository(db)

    def create_assessment(self, payload: dict):
        student = self.student_repo.get_by_id(payload["student_id"])
        if not student:
            raise NotFoundError("Student not found")

        self.concept_repo.create_if_missing(payload["concept_name"])
        return self.assessment_repo.create(**payload)