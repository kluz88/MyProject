import pytest
from fastapi.testclient import TestClient
from football_coaching_hub_backend.app.main import app
from football_coaching_hub_backend.app.services.user_service import UserService
from football_coaching_hub_backend.app.models.user import User, Token
from unittest.mock import AsyncMock
from uuid import uuid4
from datetime import datetime

# This is an integration test for the API layer.
# For simplicity and to avoid requiring a live database for this test,
# we will use FastAPI's dependency overriding to mock the service layer.

@pytest.fixture
def mock_user_service():
    return AsyncMock(spec=UserService)

@pytest.fixture
def client(mock_user_service: AsyncMock):
    app.dependency_overrides[UserService] = lambda: mock_user_service
    with TestClient(app) as c:
        yield c
    del app.dependency_overrides[UserService]


def test_register_user_success(client: TestClient, mock_user_service: AsyncMock):
    test_uuid = uuid4()
    test_datetime = datetime.now()
    mock_user_service.create_user.return_value = User(
        id=test_uuid, 
        email="test@example.com", 
        subscription_status="free", 
        created_at=test_datetime
    )

    response = client.post("/api/v1/auth/register", json={"email": "test@example.com", "password": "password123"})

    assert response.status_code == 201
    assert response.json()["email"] == "test@example.com"

def test_login_success(client: TestClient, mock_user_service: AsyncMock):
    test_uuid = uuid4()
    test_datetime = datetime.now()
    mock_user_service.authenticate_user.return_value = User(
        id=test_uuid, 
        email="test@example.com", 
        subscription_status="free", 
        created_at=test_datetime
    )

    response = client.post("/api/v1/auth/login", data={"username": "test@example.com", "password": "password123"})

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"
