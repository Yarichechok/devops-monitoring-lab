from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_endpoint_returns_ok():
    response = client.get("/health")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["service"] == "devops-monitoring-lab"
    assert "timestamp" in body


def test_root_endpoint_returns_message():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "DevOps Monitoring Lab is running"


def test_metrics_endpoint_returns_basic_values():
    response = client.get("/metrics")

    assert response.status_code == 200
    body = response.json()
    assert body["uptime_seconds"] >= 0
    assert body["request_count"] >= 0
