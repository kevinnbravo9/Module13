from uuid import uuid4

from fastapi.testclient import TestClient

from app.database import get_db
from main import app


def test_module13_authentication(db_session):
    app.dependency_overrides[get_db] = lambda: db_session

    try:
        with TestClient(app) as client:
            unique_id = uuid4().hex[:10]

            user = {
                "username": f"user_{unique_id}",
                "email": f"{unique_id}@example.com",
                "password": "SecurePass123!",
                "confirm_password": "SecurePass123!",
            }

            # Successful registration
            response = client.post("/register", json=user)
            assert response.status_code == 201, response.text
            assert response.json()["email"] == user["email"]
            assert "password" not in response.json()
            assert "password_hash" not in response.json()

            # Duplicate registration
            response = client.post("/register", json=user)
            assert response.status_code == 400

            # Successful login
            response = client.post("/login", json={
                "email": user["email"],
                "password": user["password"],
            })
            assert response.status_code == 200, response.text

            token = response.json()["access_token"]
            assert token
            assert response.json()["token_type"] == "bearer"

            # Authenticated request
            response = client.get(
                "/calculations",
                headers={"Authorization": f"Bearer {token}"},
            )
            assert response.status_code == 200, response.text

            # Incorrect password
            response = client.post("/login", json={
                "email": user["email"],
                "password": "WrongPassword123!",
            })
            assert response.status_code == 401

            # Short password
            response = client.post("/register", json={
                **user,
                "password": "123",
                "confirm_password": "123",
            })
            assert response.status_code == 422

            # Password mismatch
            response = client.post("/register", json={
                **user,
                "confirm_password": "DifferentPassword123!",
            })
            assert response.status_code == 422

            # Invalid email
            response = client.post("/register", json={
                **user,
                "email": "invalid-email",
            })
            assert response.status_code == 422

    finally:
        app.dependency_overrides.pop(get_db, None)
