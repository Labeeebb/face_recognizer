import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_notification():
    response = client.post("/api/v1/notifications/", json={"message": "Test notification"})
    assert response.status_code == 201
    assert response.json() == {"message": "Notification created successfully"}

def test_get_notifications():
    response = client.get("/api/v1/notifications/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_notification_by_id():
    response = client.get("/api/v1/notifications/1")
    assert response.status_code == 200
    assert "message" in response.json()

def test_update_notification():
    response = client.put("/api/v1/notifications/1", json={"message": "Updated notification"})
    assert response.status_code == 200
    assert response.json() == {"message": "Notification updated successfully"}

def test_delete_notification():
    response = client.delete("/api/v1/notifications/1")
    assert response.status_code == 204

def test_notification_not_found():
    response = client.get("/api/v1/notifications/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Notification not found"}