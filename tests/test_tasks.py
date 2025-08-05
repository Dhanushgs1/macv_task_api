from fastapi.testclient import TestClient
from app.main import app
from app.models import Task, Project
from app.schemas import TaskCreate, TaskResponse
from app.db.session import get_db
from sqlalchemy.orm import Session

client = TestClient(app)

def test_create_task():
    response = client.post(
        "/tasks/",
        json={
            "title": "Test Task",
            "description": "This is a test task.",
            "priority": 1,
            "due_date": "2025-08-10",
            "project_id": 1,
            "status": "pending"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["status"] == "pending"

def test_read_tasks():
    response = client.get("/tasks/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_update_task():
    response = client.patch("/tasks/1", json={"status": "completed"})
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "completed"

def test_delete_task():
    response = client.delete("/tasks/1")
    assert response.status_code == 204
    response = client.get("/tasks/1")
    assert response.status_code == 404

def test_get_task_details():
    response = client.get("/tasks/1")
    assert response.status_code == 200
    data = response.json()
    assert "title" in data
    assert "description" in data
    assert "project" in data