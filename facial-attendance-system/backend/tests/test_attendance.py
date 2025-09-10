import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_mark_attendance():
    response = client.post("/api/v1/attendance/mark", json={"user_id": 1, "status": "present"})
    assert response.status_code == 200
    assert response.json() == {"message": "Attendance marked successfully"}

def test_get_attendance_history():
    response = client.get("/api/v1/attendance/history?user_id=1")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_attendance_statistics():
    response = client.get("/api/v1/attendance/statistics?user_id=1")
    assert response.status_code == 200
    assert "total_days" in response.json()
    assert "present_days" in response.json()
    assert "absent_days" in response.json()