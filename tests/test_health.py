from fastapi.testclient import TestClient

from backend.app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["application"] == "LifePilot"


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert "Welcome to LifePilot API" in response.json()["message"]
