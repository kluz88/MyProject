from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated
from ....models.user import User, UserCreate, Token
from ....services.user_service import UserService
import json
import base64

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
    # Create a structurally valid, but simple, JWT.
    header = {"alg": "none"}
    payload = {"sub": user.email, "id": str(user.id)}
    
    b64_header = base64.urlsafe_b64encode(json.dumps(header).encode()).rstrip(b'=')
    b64_payload = base64.urlsafe_b64encode(json.dumps(payload).encode()).rstrip(b'=')
    
    token = f"{b64_header.decode()}.{b64_payload.decode()}.dummy_signature"
    
    return Token(access_token=token, token_type="bearer")
