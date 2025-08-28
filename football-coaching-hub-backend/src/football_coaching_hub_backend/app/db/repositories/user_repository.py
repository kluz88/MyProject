from fastapi import Depends
from .base import BaseRepository
from ...models.user import User, UserCreate, UserInDB
from ..session import get_db_connection
from passlib.context import CryptContext
from uuid import UUID
import asyncpg

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UserRepository(BaseRepository):
    def __init__(self, conn: asyncpg.Connection = Depends(get_db_connection)):
        super().__init__(conn)

    def get_password_hash(self, password: str) -> str:
        return pwd_context.hash(password)

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        return pwd_context.verify(plain_password, hashed_password)

    async def get_by_email(self, email: str) -> UserInDB | None:
        record = await self._conn.fetchrow("SELECT id, email, password_hash, subscription_status, created_at FROM users WHERE email = $1", email)
        if record:
            return UserInDB.model_validate(dict(record))
        return None

    async def create_user(self, user: UserCreate) -> User:
        hashed_password = self.get_password_hash(user.password)
        record = await self._conn.fetchrow(
            """INSERT INTO users (email, password_hash) 
            VALUES ($1, $2) 
            RETURNING id, email, subscription_status, created_at""",
            user.email,
            hashed_password,
        )
        return User.model_validate(record)
