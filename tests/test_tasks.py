import pytest

from fastapi.testclient import TestClient
from app.main import app
from app.services.task_service import task_service


@pytest.fixture(autouse=True)
def reset_task_storage():
    task_service.reset()


client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_create_task():
    response = client.post(
        "/tasks",
        json={
            "title": "Learn pytest",
            "description": "Write automated API tests"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Learn pytest"
    assert data["description"] == "Write automated API tests"
    assert data["completed"] is False
    assert isinstance(data["id"], int)


def test_get_tasks_when_empty():
    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.json() == []


def test_get_task_by_id():
    create_response = client.post(
        "/tasks",
        json={
            "title": "Learn FastAPI",
            "description": "Practice GET requests"
        }
    )

    task_id = create_response.json()["id"]

    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["title"] == "Learn FastAPI"


def test_get_nonexistent_task():
    response = client.get("/tasks/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}


def test_update_task():
    created = client.post(
        "/tasks",
        json={
            "title": "Original title",
            "description": "Original description"
        }
    )

    task_id = created.json()["id"]

    response = client.put(
        f"/tasks/{task_id}",
        json={
            "title": "Updated title",
            "description": "Updated description",
            "completed": True
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated title"
    assert response.json()["completed"] is True


def test_patch_task():
    created = client.post(
        "/tasks",
        json={
            "title": "Learn testing",
            "description": "Practice PATCH"
        }
    )

    task_id = created.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"completed": True}
    )

    assert response.status_code == 200
    assert response.json()["completed"] is True
    assert response.json()["title"] == "Learn testing"


def test_delete_task():
    created = client.post(
        "/tasks",
        json={
            "title": "Temporary task",
            "description": "Delete this task"
        }
    )

    task_id = created.json()["id"]

    delete_response = client.delete(f"/tasks/{task_id}")

    assert delete_response.status_code == 204
    assert delete_response.content == b""

    get_response = client.get(f"/tasks/{task_id}")

    assert get_response.status_code == 404


def test_create_task_with_empty_title():
    response = client.post(
        "/tasks",
        json={
            "title": "",
            "description": "Invalid task"
        }
    )

    assert response.status_code == 422


def test_invalid_task_does_not_get_created():
    client.post(
        "/tasks",
        json={"title": ""}
    )

    response = client.get("/tasks")

    assert response.json() == []