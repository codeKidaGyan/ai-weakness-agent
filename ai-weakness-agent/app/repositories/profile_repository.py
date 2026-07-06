from sqlalchemy.orm import Session
from app.models.learning_profile import LearningProfile
from app.models.recommendation import Recommendation


class ProfileRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_profile(self, student_id: int) -> LearningProfile | None:
        return self.db.query(LearningProfile).filter(LearningProfile.student_id == student_id).first()

    def upsert_profile(self, student_id: int, payload: dict) -> LearningProfile:
        profile = self.get_profile(student_id)
        if profile is None:
            profile = LearningProfile(student_id=student_id, **payload)
            self.db.add(profile)
        else:
            for key, value in payload.items():
                setattr(profile, key, value)
        self.db.commit()
        self.db.refresh(profile)
        return profile

    def replace_recommendations(self, student_id: int, recommendations: list[dict]) -> list[Recommendation]:
        self.db.query(Recommendation).filter(Recommendation.student_id == student_id).delete()
        saved = []
        for item in recommendations:
            rec = Recommendation(student_id=student_id, **item)
            self.db.add(rec)
            saved.append(rec)
        self.db.commit()
        for rec in saved:
            self.db.refresh(rec)
        return saved

    def get_recommendations(self, student_id: int) -> list[Recommendation]:
        return (
            self.db.query(Recommendation)
            .filter(Recommendation.student_id == student_id)
            .order_by(Recommendation.confidence.desc())
            .all()
        )