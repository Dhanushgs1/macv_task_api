from fastapi.testclient import TestClient
from app.main import app
from app.models import Project
from app.schemas import ProjectCreate, ProjectResponse
from sqlalchemy.orm import Session
from app.db.session import get_db

client = TestClient(app)

def test_create_project(db: Session):
    project_data = {"name": "Test Project", "description": "A project for testing"}
    response = client.post("/projects/", json=project_data)
    assert response.status_code == 201
    assert response.json()["name"] == project_data["name"]

def test_get_projects(db: Session):
    response = client.get("/projects/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_project_details(db: Session):
    project = Project(name="Detailed Project", description="Details for testing")
    db.add(project)
    db.commit()
    response = client.get(f"/projects/{project.id}")
    assert response.status_code == 200
    assert response.json()["name"] == project.name

def test_update_project(db: Session):
    project = Project(name="Update Project", description="To be updated")
    db.add(project)
    db.commit()
    updated_data = {"name": "Updated Project", "description": "Updated description"}
    response = client.patch(f"/projects/{project.id}", json=updated_data)
    assert response.status_code == 200
    assert response.json()["name"] == updated_data["name"]

def test_delete_project(db: Session):
    project = Project(name="Delete Project", description="To be deleted")
    db.add(project)
    db.commit()
    response = client.delete(f"/projects/{project.id}")
    assert response.status_code == 204
    assert db.query(Project).filter(Project.id == project.id).first() is None