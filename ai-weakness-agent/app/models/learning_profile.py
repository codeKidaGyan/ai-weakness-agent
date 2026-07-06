from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey, Text
from sqlalchemy.sql import func
from app.db.base import Base


class LearningProfile(Base):
    __tablename__ = "learning_profiles"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False, index=True)
    overall_learning_health = Column(Float, nullable=False, default=0.0)
    study_consistency = Column(Float, nullable=False, default=0.0)
    revision_effectiveness = Column(Float, nullable=False, default=0.0)
    mastered_concepts = Column(Text, nullable=False, default="")
    learning_concepts = Column(Text, nullable=False, default="")
    weak_concepts = Column(Text, nullable=False, default="")
    critical_weaknesses = Column(Text, nullable=False, default="")
    forgotten_concepts = Column(Text, nullable=False, default="")
    recently_improved = Column(Text, nullable=False, default="")
    recently_declined = Column(Text, nullable=False, default="")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())