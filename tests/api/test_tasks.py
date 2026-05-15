import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from pytrack.api.app import app
from pytrack.database.base import Base
from pytrack.database.session import get_db

@pytest.fixture
def client():
    engine = create_engine(
        'sqlite:///:memory:',
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)

    def override_get_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_db] = override_get_session
    with TestClient(app) as client:
        yield client
    app.dependency_overrides.clear()
    Base.metadata.drop_all(engine)

def test_create_task(client):
    # POST /tasks with {"title": "Write tests"}, expect 201 and response contains id and title
    response = client.post("/tasks", json={"title": "Write tests"})
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["title"] == "Write tests"
    assert data["status"] == "todo"

def test_list_tasks(client):
    # POST two tasks, then GET /tasks and expect 200 and response contains list of two tasks with correct titles
    client.post("/tasks", json={"title": "Task 1"})
    client.post("/tasks", json={"title": "Task 2"})
    response = client.get("/tasks")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["title"] == "Task 1"
    assert data[1]["title"] == "Task 2"
    assert data[0]["status"] == "todo"
    assert data[1]["status"] == "todo"

def test_get_task(client):
    # POST a task, then GET /tasks/{id} and expect 200 and response contains correct id and title
    response = client.post("/tasks", json={"title": "Get Task"})
    task_id = response.json()["id"]
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["title"] == "Get Task"
    assert data["status"] == "todo"

def test_update_task(client):
    # POST a task, then PATCH /tasks/{id} with {"title": "Updated Task"}, expect 200 and response contains updated title
    response = client.post("/tasks", json={"title": "Old Task"})
    task_id = response.json()["id"]
    response = client.patch(f"/tasks/{task_id}", json={"title": "Updated Task"})
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["title"] == "Updated Task"
    assert data["status"] == "todo"

def test_delete_task(client):
    # POST a task, then DELETE /tasks/{id}, expect 204, then GET /tasks/{id} and expect 404
    response = client.post("/tasks", json={"title": "Delete Task"})
    task_id = response.json()["id"]
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 204
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 404

def test_start_task(client):
    # POST a task, then PATCH /tasks/{id}/start
    # expect 200, response status == "in_progress"
    response = client.post("/tasks", json={"title": "Start Task"})
    task_id = response.json()["id"]
    response = client.patch(f"/tasks/{task_id}/start")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["status"] == "in_progress"

def test_complete_task(client):
    # POST a task, start it, then PATCH /tasks/{id}/complete
    # expect 200, response status == "done"
    response = client.post("/tasks", json={"title": "Complete Task"})
    task_id = response.json()["id"]
    client.patch(f"/tasks/{task_id}/start")
    response = client.patch(f"/tasks/{task_id}/complete")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["status"] == "done"
