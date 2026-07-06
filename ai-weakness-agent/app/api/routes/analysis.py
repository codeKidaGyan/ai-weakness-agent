from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.schemas.analysis import AnalysisResponse
from app.services.weakness_service import WeaknessService
from app.services.recommendation_service import RecommendationService

router = APIRouter(prefix="/analysis", tags=["Analysis"])


@router.get("/{student_id}", response_model=AnalysisResponse)
def analyze_student(student_id: int, db: Session = Depends(get_db)):
    weakness_service = WeaknessService(db)
    recommendation_service = RecommendationService()

    weak_concepts = weakness_service.analyze_student_weaknesses(student_id)
    recommendations = recommendation_service.build_recommendations(weak_concepts)

    return {
        "student_id": student_id,
        "weak_concepts": weak_concepts,
        "recommendations": recommendations,
    }