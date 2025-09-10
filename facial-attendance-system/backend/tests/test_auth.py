import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_login_success():
    response = client.post("/api/v1/auth/login", json={"username": "testuser", "password": "testpassword"})
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_failure():
    response = client.post("/api/v1/auth/login", json={"username": "wronguser", "password": "wrongpassword"})
    assert response.status_code == 401
    assert response.json() == {"detail": "Invalid credentials"}

def test_register_user():
    response = client.post("/api/v1/auth/register", json={"username": "newuser", "password": "newpassword"})
    assert response.status_code == 201
    assert response.json() == {"username": "newuser"}

def test_register_user_existing():
    client.post("/api/v1/auth/register", json={"username": "existinguser", "password": "password"})
    response = client.post("/api/v1/auth/register", json={"username": "existinguser", "password": "password"})
    assert response.status_code == 400
    assert response.json() == {"detail": "User already exists"}

def test_protected_route():
    login_response = client.post("/api/v1/auth/login", json={"username": "testuser", "password": "testpassword"})
    token = login_response.json()["access_token"]
    response = client.get("/api/v1/protected", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json() == {"message": "Protected content"}