from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "AI Weakness Agent" in response.json()["message"]


def test_create_student():
    response = client.post(
        "/api/v1/students/",
        json={
            "full_name": "Aman Kumar",
            "email": "aman@example.com",
            "grade_level": "Class 12"
        },
    )
    assert response.status_code == 200
    assert response.json()["email"] == "aman@example.com"