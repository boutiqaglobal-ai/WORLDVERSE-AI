from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_world_catalogue():
    response = client.get("/api/worlds")
    assert response.status_code == 200
    assert any(item["id"] == "frozen-frontier" for item in response.json()["items"])\n    assert any(item["id"] == "athran" for item in response.json()["items"])



def test_athran_game_route():
    response = client.get("/games/athran/")
    assert response.status_code == 200
    assert "ATHRAN" in response.text
    assert "وادي الندى" in response.text
\n\ndef test_athran_has_bilingual_controls():\n    response = client.get("/games/athran/")\n    assert "English" in response.text\n    assert "localStorage" in response.text\n