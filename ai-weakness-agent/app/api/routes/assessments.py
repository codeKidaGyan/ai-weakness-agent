from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.schemas.assessment import AssessmentCreate, AssessmentResponse
from app.services.assessment_service import AssessmentService
from app.core.errors import NotFoundError

router = APIRouter(prefix="/assessments", tags=["Assessments"])


@router.post("/", response_model=AssessmentResponse)
def create_assessment(payload: AssessmentCreate, db: Session = Depends(get_db)):
    service = AssessmentService(db)
    try:
        assessment = service.create_assessment(payload.model_dump())
        return assessment
    except NotFoundError as exc:
        raise HTTPException(status_code=404, detail=exc.message) from exc