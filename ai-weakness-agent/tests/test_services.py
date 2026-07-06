from app.services.recommendation_service import RecommendationService


def test_recommendation_service():
    service = RecommendationService()
    weak_concepts = [
        {
            "concept_name": "Dynamic Programming",
            "weakness_score": 80,
            "confidence": 90,
            "trend": "declining",
            "reason": "frequent incorrect answers, slow response time",
        }
    ]
    result = service.build_recommendations(weak_concepts)
    assert result[0]["priority"] == "Critical"
    assert "Recursion" in result[0]["recommendation_text"]