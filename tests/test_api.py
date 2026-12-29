from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "online"}


def test_analyze_ticket():
    response = client.post(
        "/tickets/analyze",
        json={
            "title": "Problema de conexão",
            "description": "Cliente está sem internet."
        }
    )

    assert response.status_code == 200
    assert response.json()["category"] == "technical"
    assert response.json()["priority"] == "high"
    assert response.json()["analysis_mode"] == "rules"


def test_invalid_ticket():
    response = client.post(
        "/tickets/analyze",
        json={
            "title": "A",
            "description": "curto"
        }
    )

    assert response.status_code == 422