import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.app.database.connection import Base, get_db
from backend.app.main import app


@pytest.fixture
def client():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine,
    )

    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()


def test_create_task(client):
    response = client.post(
        "/api/v1/tasks",
        json={
            "title": "Zrobić zakupy",
            "category": "shopping",
            "priority": "medium",
            "estimated_minutes": 45,
        },
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Zrobić zakupy"
    assert response.json()["user_id"] == 1


def test_get_tasks(client):
    client.post(
        "/api/v1/tasks",
        json={"title": "Nauczyć się Pythona"},
    )

    response = client.get("/api/v1/tasks")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_update_task(client):
    create_response = client.post(
        "/api/v1/tasks",
        json={"title": "Stare zadanie"},
    )

    task_id = create_response.json()["id"]

    response = client.patch(
        f"/api/v1/tasks/{task_id}",
        json={"priority": "high"},
    )

    assert response.status_code == 200
    assert response.json()["priority"] == "high"


def test_delete_task(client):
    create_response = client.post(
        "/api/v1/tasks",
        json={"title": "Zadanie do usunięcia"},
    )

    task_id = create_response.json()["id"]

    response = client.delete(f"/api/v1/tasks/{task_id}")

    assert response.status_code == 204

    get_response = client.get(f"/api/v1/tasks/{task_id}")

    assert get_response.status_code == 404


def test_create_task_with_invalid_estimated_time(client):
    response = client.post(
        "/api/v1/tasks",
        json={
            "title": "Nieprawidłowe zadanie",
            "estimated_minutes": 0,
        },
    )

    assert response.status_code == 422


def test_create_task_without_title(client):
    response = client.post(
        "/api/v1/tasks",
        json={
            "category": "shopping",
            "priority": "medium",
        },
    )

    assert response.status_code == 422


def test_create_task_with_invalid_priority(client):
    response = client.post(
        "/api/v1/tasks",
        json={
            "title": "Zrobić zakupy",
            "priority": "urgent",
        },
    )

    assert response.status_code == 422


def test_get_nonexistent_task(client):
    response = client.get("/api/v1/tasks/9999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"


def test_user_cannot_access_another_users_task(client):
    from backend.app.database.connection import SessionLocal
    from backend.app.database.models import Task

    db = SessionLocal()

    try:
        foreign_task = Task(
            user_id=2,
            title="Prywatne zadanie innego użytkownika",
            priority="medium",
            status="pending",
        )

        db.add(foreign_task)
        db.commit()
        db.refresh(foreign_task)

        task_id = foreign_task.id
    finally:
        db.close()

    response = client.get(f"/api/v1/tasks/{task_id}")

    assert response.status_code == 404


def test_create_task_with_empty_title(client):
    response = client.post(
        "/api/v1/tasks",
        json={
            "title": "",
        },
    )

    assert response.status_code == 422


def test_create_task_with_negative_estimated_time(client):
    response = client.post(
        "/api/v1/tasks",
        json={
            "title": "Trening",
            "estimated_minutes": -30,
        },
    )

    assert response.status_code == 422


def test_create_task_with_invalid_status(client):
    response = client.post(
        "/api/v1/tasks",
        json={
            "title": "Nauka Pythona",
            "status": "unknown",
        },
    )

    assert response.status_code == 422


def test_update_task_with_empty_title(client):
    create_response = client.post(
        "/api/v1/tasks",
        json={
            "title": "Nauka",
        },
    )

    task_id = create_response.json()["id"]

    response = client.patch(
        f"/api/v1/tasks/{task_id}",
        json={
            "title": "",
        },
    )

    assert response.status_code == 422
