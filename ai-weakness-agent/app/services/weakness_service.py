from collections import defaultdict
from sqlalchemy.orm import Session
from app.repositories.assessment_repository import AssessmentRepository
from app.utils.scoring import (
    accuracy_ratio,
    time_penalty,
    difficulty_weight,
    weakness_score,
    confidence_score,
)
from app.services.trend_service import TrendService


class WeaknessService:
    def __init__(self, db: Session):
        self.assessment_repo = AssessmentRepository(db)
        self.trend_service = TrendService()

    def analyze_student_weaknesses(self, student_id: int) -> list[dict]:
        assessments = self.assessment_repo.get_by_student(student_id)
        grouped = defaultdict(list)
        for item in assessments:
            grouped[item.concept_name].append(item)

        results = []
        for concept_name, items in grouped.items():
            attempts = len(items)
            accuracy = sum(accuracy_ratio(i.score_obtained, i.max_score) for i in items) / attempts
            incorrect_rate = sum(1 for i in items if i.is_correct == 0) / attempts
            avg_time_penalty = sum(time_penalty(i.time_taken_seconds) for i in items) / attempts
            avg_difficulty = sum(difficulty_weight(i.difficulty) for i in items) / attempts
            trend = self.trend_service.determine_trend(items)
            decline_factor = 1.0 if trend == "declining" else 0.3 if trend == "stable" else 0.0
            consistency = 1.0 - abs(0.5 - accuracy)

            score = weakness_score(
                accuracy=accuracy,
                incorrect_rate=incorrect_rate,
                avg_time_penalty=avg_time_penalty,
                decline_factor=decline_factor,
                difficulty_factor=avg_difficulty,
            )
            confidence = confidence_score(attempts, consistency)

            if score >= 35:
                reason_parts = []
                if incorrect_rate > 0.4:
                    reason_parts.append("frequent incorrect answers")
                if avg_time_penalty > 0.1:
                    reason_parts.append("slow response time")
                if trend == "declining":
                    reason_parts.append("performance is declining")
                if accuracy < 0.5:
                    reason_parts.append("low concept accuracy")

                results.append(
                    {
                        "concept_name": concept_name,
                        "weakness_score": score,
                        "confidence": confidence,
                        "trend": trend,
                        "reason": ", ".join(reason_parts) if reason_parts else "consistent weakness detected",
                    }
                )

        results.sort(key=lambda x: x["weakness_score"], reverse=True)
        return results