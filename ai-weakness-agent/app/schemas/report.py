from pydantic import BaseModel


class LearningProfileResponse(BaseModel):
    student_id: int
    overall_learning_health: float
    study_consistency: float
    revision_effectiveness: float
    mastered_concepts: list[str]
    learning_concepts: list[str]
    weak_concepts: list[str]
    critical_weaknesses: list[str]
    forgotten_concepts: list[str]
    recently_improved: list[str]
    recently_declined: list[str]


class FullReportResponse(BaseModel):
    student_id: int
    profile: LearningProfileResponse
    summary: str