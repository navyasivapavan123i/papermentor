from fastapi.testclient import TestClient

from app.main import app


def test_register_and_login() -> None:
    with TestClient(app) as client:
        register = client.post("/api/auth/register", json={"email": "test@example.com", "password": "password123"})
        assert register.status_code == 200
        token = register.json()["access_token"]
        assert token

        login = client.post("/api/auth/login", json={"email": "test@example.com", "password": "password123"})
        assert login.status_code == 200
