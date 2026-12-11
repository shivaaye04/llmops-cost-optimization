from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_generate_mock():
    r = client.post("/generate", json={"prompt": "hello", "max_tokens": 10})
    assert r.status_code == 200
    body = r.json()
    assert "text" in body
    assert body["tokens"] > 0