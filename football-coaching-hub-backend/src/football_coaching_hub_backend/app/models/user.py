from pydantic import BaseModel, EmailStr
from uuid import UUID
from datetime import datetime
from enum import Enum

class SubscriptionStatus(str, Enum):
    free = "free"
    pro = "pro"

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: UUID
    subscription_status: SubscriptionStatus
    created_at: datetime

    model_config = {"from_attributes": True}

class UserInDB(User):
    password_hash: str

class Token(BaseModel):
    access_token: str
    token_type: str
