from pydantic import BaseModel


class WeaknessItem(BaseModel):
    concept_name: str
    weakness_score: float
    confidence: float
    trend: str
    reason: str


class RecommendationItem(BaseModel):
    concept_name: str
    priority: str
    confidence: float
    reason: str
    recommendation_text: str
    expected_improvement: str


class AnalysisResponse(BaseModel):
    student_id: int
    weak_concepts: list[WeaknessItem]
    recommendations: list[RecommendationItem]