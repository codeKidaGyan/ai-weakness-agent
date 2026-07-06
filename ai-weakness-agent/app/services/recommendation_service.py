from app.utils.dependency_graph import get_prerequisites


class RecommendationService:
    def build_recommendations(self, weak_concepts: list[dict]) -> list[dict]:
        recommendations = []

        for item in weak_concepts:
            concept = item["concept_name"]
            prerequisites = get_prerequisites(concept)

            reason = item["reason"]
            if prerequisites:
                recommendation_text = f"Revise {', '.join(prerequisites)} before focusing again on {concept}."
            else:
                recommendation_text = f"Practice {concept} with targeted questions, short revision sessions, and error review."

            if item["weakness_score"] >= 75:
                priority = "Critical"
                expected_improvement = "High"
            elif item["weakness_score"] >= 55:
                priority = "High"
                expected_improvement = "Medium-High"
            else:
                priority = "Medium"
                expected_improvement = "Medium"

            recommendations.append(
                {
                    "concept_name": concept,
                    "priority": priority,
                    "confidence": item["confidence"],
                    "reason": reason,
                    "recommendation_text": recommendation_text,
                    "expected_improvement": expected_improvement,
                }
            )

        return recommendations