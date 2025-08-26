from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated
from ....models.user import User, UserCreate, Token
from ....services.user_service import UserService

router = APIRouter()

@router.post("/register", response_model=User, status_code=status.HTTP_201_CREATED)
async def register_user(
    user_create: UserCreate, 
    user_service: UserService = Depends()
) -> User:
    return await user_service.create_user(user_create)

@router.post("/login", response_model=Token)
async def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    user_service: UserService = Depends()
) -> Token:
    user = await user_service.authenticate_user(
        email=form_data.username, password=form_data.password
    )
    # Note: In a real app, we would generate a real JWT here.
    # For now, we return a dummy token as per the story requirements.
    return Token(access_token=f"dummy_token_for_{user.email}", token_type="bearer")
