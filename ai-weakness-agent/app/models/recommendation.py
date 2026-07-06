from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey, Text
from sqlalchemy.sql import func
from app.db.base import Base


class Recommendation(Base):
    __tablename__ = "recommendations"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False, index=True)
    concept_name = Column(String, nullable=False, index=True)
    priority = Column(String, nullable=False)
    confidence = Column(Float, nullable=False)
    reason = Column(Text, nullable=False)
    recommendation_text = Column(Text, nullable=False)
    expected_improvement = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())