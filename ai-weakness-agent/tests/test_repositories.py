from app.utils.helpers import list_to_csv, csv_to_list


def test_csv_helpers():
    items = ["Recursion", "Dynamic Programming"]
    value = list_to_csv(items)
    parsed = csv_to_list(value)
    assert "Recursion" in parsed
    assert "Dynamic Programming" in parsed