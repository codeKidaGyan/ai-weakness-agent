from sqlalchemy.orm import Session
from app.repositories.assessment_repository import AssessmentRepository
from app.repositories.profile_repository import ProfileRepository
from app.utils.helpers import list_to_csv, csv_to_list
from app.utils.scoring import accuracy_ratio
from app.services.weakness_service import WeaknessService
from app.services.recommendation_service import RecommendationService
from collections import defaultdict


class ReportService:
    def __init__(self, db: Session):
        self.assessment_repo = AssessmentRepository(db)
        self.profile_repo = ProfileRepository(db)
        self.weakness_service = WeaknessService(db)
        self.recommendation_service = RecommendationService()

    def generate_profile(self, student_id: int):
        assessments = self.assessment_repo.get_by_student(student_id)
        grouped = defaultdict(list)
        for item in assessments:
            grouped[item.concept_name].append(item)

        mastered = []
        learning = []
        weak = []
        critical = []
        forgotten = []
        improved = []
        declined = []

        total_accuracy = []
        for concept, items in grouped.items():
            accuracies = [accuracy_ratio(i.score_obtained, i.max_score) for i in items]
            avg_acc = sum(accuracies) / len(accuracies)
            total_accuracy.extend(accuracies)

            if avg_acc >= 0.8:
                mastered.append(concept)
            elif avg_acc >= 0.55:
                learning.append(concept)
            else:
                weak.append(concept)

            if len(items) >= 3 and avg_acc < 0.4:
                critical.append(concept)

            if len(items) >= 2 and accuracies[-1] < accuracies[0] - 0.2:
                forgotten.append(concept)
                declined.append(concept)
            elif len(items) >= 2 and accuracies[-1] > accuracies[0] + 0.2:
                improved.append(concept)

        overall_learning_health = round((sum(total_accuracy) / len(total_accuracy)) * 100, 2) if total_accuracy else 0.0
        study_consistency = round(min(len(assessments) / 20.0, 1.0) * 100, 2)
        revision_effectiveness = round((len(improved) / max(1, len(grouped))) * 100, 2)

        payload = {
            "overall_learning_health": overall_learning_health,
            "study_consistency": study_consistency,
            "revision_effectiveness": revision_effectiveness,
            "mastered_concepts": list_to_csv(mastered),
            "learning_concepts": list_to_csv(learning),
            "weak_concepts": list_to_csv(weak),
            "critical_weaknesses": list_to_csv(critical),
            "forgotten_concepts": list_to_csv(forgotten),
            "recently_improved": list_to_csv(improved),
            "recently_declined": list_to_csv(declined),
        }

        profile = self.profile_repo.upsert_profile(student_id, payload)

        weakness_items = self.weakness_service.analyze_student_weaknesses(student_id)
        recommendations = self.recommendation_service.build_recommendations(weakness_items)
        self.profile_repo.replace_recommendations(student_id, recommendations)

        return {
            "student_id": student_id,
            "overall_learning_health": profile.overall_learning_health,
            "study_consistency": profile.study_consistency,
            "revision_effectiveness": profile.revision_effectiveness,
            "mastered_concepts": csv_to_list(profile.mastered_concepts),
            "learning_concepts": csv_to_list(profile.learning_concepts),
            "weak_concepts": csv_to_list(profile.weak_concepts),
            "critical_weaknesses": csv_to_list(profile.critical_weaknesses),
            "forgotten_concepts": csv_to_list(profile.forgotten_concepts),
            "recently_improved": csv_to_list(profile.recently_improved),
            "recently_declined": csv_to_list(profile.recently_declined),
        }

    def build_full_report(self, student_id: int):
        profile = self.generate_profile(student_id)
        summary = (
            f"Student {student_id} currently has {len(profile['weak_concepts'])} weak concepts and "
            f"{len(profile['mastered_concepts'])} mastered concepts. "
            f"Overall learning health is {profile['overall_learning_health']}%."
        )
        return {
            "student_id": student_id,
            "profile": profile,
            "summary": summary,
        }