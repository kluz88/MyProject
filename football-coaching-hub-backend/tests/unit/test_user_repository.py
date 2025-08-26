import pytest
from unittest.mock import AsyncMock, MagicMock
from football_coaching_hub_backend.app.db.repositories.user_repository import UserRepository
from football_coaching_hub_backend.app.models.user import UserCreate
from uuid import uuid4
from datetime import datetime

@pytest.fixture
def mock_conn():
    return AsyncMock()

@pytest.mark.asyncio
async def test_create_user(mock_conn):
    user_repo = UserRepository(mock_conn)
    user_create = UserCreate(email="test@example.com", password="password123")

    test_uuid = uuid4()
    test_datetime = datetime.now()

    # Mock the return value of fetchrow
    mock_conn.fetchrow.return_value = {
        'id': test_uuid, 
        'email': 'test@example.com',
        'subscription_status': 'free',
        'created_at': test_datetime
    }

    # Spy on the password hashing
    user_repo.get_password_hash = MagicMock(return_value="hashed_password")

    new_user = await user_repo.create_user(user_create)

    user_repo.get_password_hash.assert_called_once_with("password123")

    mock_conn.fetchrow.assert_called_once_with(
        """INSERT INTO users (email, password_hash) 
            VALUES ($1, $2) 
            RETURNING id, email, subscription_status, created_at""",
        "test@example.com",
        "hashed_password"
    )

    assert new_user.email == user_create.email
    assert new_user.id == test_uuid

@pytest.mark.asyncio
async def test_get_by_email(mock_conn):
    user_repo = UserRepository(mock_conn)
    email = "test@example.com"

    test_uuid = uuid4()
    test_datetime = datetime.now()

    mock_conn.fetchrow.return_value = {
        'id': test_uuid, 
        'email': email,
        'subscription_status': 'free',
        'created_at': test_datetime,
        'password_hash': 'hashed_password'
    }

    user = await user_repo.get_by_email(email)

    mock_conn.fetchrow.assert_called_once_with(
        "SELECT * FROM users WHERE email = $1",
        email
    )

    assert user.email == email
    assert user.id == test_uuid
