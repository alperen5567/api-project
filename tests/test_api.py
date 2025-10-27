import os
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

os.environ.setdefault("SECRET_KEY", "test-secret-key")
os.environ.setdefault("DATABASE_URL", "sqlite:///./test_healthhub.db")

from app.config import get_settings
from app.database import Base, get_db

get_settings.cache_clear()

from app.main import app


DATABASE_PATH = Path("test_healthhub.db")
engine = create_engine(
    os.environ["DATABASE_URL"],
    connect_args={"check_same_thread": False},
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


@pytest.fixture(autouse=True)
def prepare_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)
    engine.dispose()
    if DATABASE_PATH.exists():
        DATABASE_PATH.unlink()


def test_register_and_login_user():
    response = client.post(
        "/users/register",
        json={"username": "tester", "email": "tester@example.com", "password": "StrongPass1"},
    )
    assert response.status_code == 200, response.text
    data = response.json()
    assert data["email"] == "tester@example.com"
    assert "id" in data

    login_response = client.post(
        "/users/login", data={"username": "tester@example.com", "password": "StrongPass1"}
    )
    assert login_response.status_code == 200, login_response.text
    token_data = login_response.json()
    assert token_data["token_type"] == "bearer"
    assert token_data["access_token"]


def test_register_rejects_weak_password():
    response = client.post(
        "/users/register",
        json={"username": "weakuser", "email": "weak@example.com", "password": "short"},
    )
    assert response.status_code == 422


def test_health_data_crud_flow():
    client.post(
        "/users/register",
        json={"username": "datauser", "email": "data@example.com", "password": "StrongPass1"},
    )
    login_response = client.post(
        "/users/login", data={"username": "data@example.com", "password": "StrongPass1"}
    )
    token = login_response.json()["access_token"]

    create_response = client.post(
        "/healthdata/",
        headers={"Authorization": f"Bearer {token}"},
        json={"weight": 75.5, "heart_rate": 70, "sleep_hours": 7.5, "steps": 8000},
    )
    assert create_response.status_code == 200, create_response.text
    created = create_response.json()
    assert created["weight"] == 75.5

    list_response = client.get("/healthdata/", headers={"Authorization": f"Bearer {token}"})
    assert list_response.status_code == 200
    items = list_response.json()
    assert len(items) == 1
    assert items[0]["steps"] == 8000
