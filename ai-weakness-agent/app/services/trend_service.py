from app.models.assessment import Assessment
from app.utils.scoring import accuracy_ratio


class TrendService:
    def determine_trend(self, assessments: list[Assessment]) -> str:
        if len(assessments) < 2:
            return "stable"

        accuracies = [accuracy_ratio(a.score_obtained, a.max_score) for a in assessments]
        first_half = sum(accuracies[: len(accuracies) // 2]) / max(1, len(accuracies[: len(accuracies) // 2]))
        second_half = sum(accuracies[len(accuracies) // 2 :]) / max(1, len(accuracies[len(accuracies) // 2 :]))

        if second_half > first_half + 0.1:
            return "improving"
        if second_half < first_half - 0.1:
            return "declining"
        return "stable"