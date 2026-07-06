from app.utils.helpers import safe_divide


def accuracy_ratio(score_obtained: float, max_score: float) -> float:
    return safe_divide(score_obtained, max_score)


def time_penalty(time_taken_seconds: float) -> float:
    if time_taken_seconds <= 60:
        return 0.0
    if time_taken_seconds <= 180:
        return 0.1
    if time_taken_seconds <= 300:
        return 0.2
    return 0.3


def difficulty_weight(difficulty: float) -> float:
    return min(max(difficulty / 5.0, 0.2), 1.0)


def weakness_score(
    accuracy: float,
    incorrect_rate: float,
    avg_time_penalty: float,
    decline_factor: float,
    difficulty_factor: float,
) -> float:
    score = (
        (1 - accuracy) * 0.35
        + incorrect_rate * 0.25
        + avg_time_penalty * 0.15
        + decline_factor * 0.15
        + difficulty_factor * 0.10
    )
    return round(min(max(score * 100, 0), 100), 2)


def confidence_score(attempts: int, consistency: float) -> float:
    raw = min(1.0, (attempts / 6.0) * 0.7 + consistency * 0.3)
    return round(raw * 100, 2)