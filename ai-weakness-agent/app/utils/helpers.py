def safe_divide(a: float, b: float) -> float:
    return a / b if b else 0.0


def csv_to_list(value: str) -> list[str]:
    if not value:
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


def list_to_csv(items: list[str]) -> str:
    return ", ".join(sorted(set(items)))