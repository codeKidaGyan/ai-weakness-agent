from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey, Text
from sqlalchemy.sql import func
from app.db.base import Base


class Assessment(Base):
    __tablename__ = "assessments"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False, index=True)
    subject = Column(String, nullable=False)
    assessment_name = Column(String, nullable=False)
    concept_name = Column(String, nullable=False, index=True)
    score_obtained = Column(Float, nullable=False)
    max_score = Column(Float, nullable=False)
    difficulty = Column(Float, nullable=False, default=1.0)
    time_taken_seconds = Column(Float, nullable=False, default=0.0)
    is_correct = Column(Integer, nullable=False, default=0)
    question_text = Column(Text, nullable=True)
    taken_at = Column(DateTime(timezone=True), server_default=func.now())