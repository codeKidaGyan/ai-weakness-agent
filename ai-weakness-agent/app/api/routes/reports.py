from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.schemas.report import LearningProfileResponse, FullReportResponse
from app.services.report_service import ReportService

router = APIRouter(prefix="/reports", tags=["Reports"])


@router.get("/profile/{student_id}", response_model=LearningProfileResponse)
def get_profile(student_id: int, db: Session = Depends(get_db)):
    service = ReportService(db)
    return service.generate_profile(student_id)


@router.get("/full/{student_id}", response_model=FullReportResponse)
def get_full_report(student_id: int, db: Session = Depends(get_db)):
    service = ReportService(db)
    return service.build_full_report(student_id)