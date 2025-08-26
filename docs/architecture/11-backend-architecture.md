### **11. Backend Architecture**

#### **Service Architecture**

We will structure our FastAPI application following best practices for separation of concerns, making the codebase clean, testable, and maintainable.

**Controller/Route Organization**

The project will be organized by feature, with clear separation between the API layer (routes), business logic (services), and data access (repositories).

```plaintext
fastapi-app/
├── app/
│   ├── __init__.py
│   ├── main.py             # FastAPI app instantiation and middleware
│   │
│   ├── api/
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── api.py      # Main v1 router
│   │       └── endpoints/
│   │           ├── __init__.py
│   │           ├── content.py
│   │           └── subscriptions.py
│   │
│   ├── core/
│   │   └── config.py       # Configuration settings
│   │
│   ├── db/
│   │   ├── __init__.py
│   │   ├── base.py         # Base for SQLAlchemy models (if used)
│   │   └── session.py      # Database session management
│   │
│   ├── models/             # Pydantic schemas for request/response
│   │   ├── __init__.py
│   │   ├── content.py
│   │   └── user.py
│   │
│   └── services/           # Business logic layer
│       ├── __init__.py
│       └── subscription_service.py
│
└── tests/                  # Pytest tests
```

**Controller Template**

API routes will be defined in the `endpoints` directory. They will be responsible for handling HTTP requests, validating data using Pydantic models, and calling the appropriate service to execute the business logic.

```python
# File: app/api/v1/endpoints/subscriptions.py
from fastapi import APIRouter, Depends, Request
from app.services.subscription_service import SubscriptionService
from app.models.user import User # Assuming a user model for auth

router = APIRouter()

# This is a placeholder for a dependency that gets the current user
def get_current_user() -> User:
    # In a real app, this would decode a JWT
    return User(id="123", email="test@example.com")

@router.post("/create-checkout")
async def create_checkout_session(
    request: Request,
    current_user: User = Depends(get_current_user),
    sub_service: SubscriptionService = Depends(), # FastAPI injects the service
):
    """
    Creates a new Stripe checkout session for the current user.
    """
    session_url = await sub_service.create_session(user=current_user)
    return {"checkout_url": session_url}

@router.post("/stripe-webhook")
async def handle_stripe_webhook(request: Request, sub_service: SubscriptionService = Depends()):
    """
    Handles incoming webhooks from Stripe to confirm payments.
    """
    payload = await request.body()
    sig_header = request.headers.get('stripe-signature')
    await sub_service.handle_webhook(payload=payload, sig_header=sig_header)
    return {"status": "success"}

```

---
#### **Database Architecture**

This section defines the patterns our FastAPI service will use to connect to and interact with the Supabase PostgreSQL database.

**Schema Design**

The definitive database schema is the SQL DDL defined previously in the main **Database Schema** section of this document. All backend code must adhere to those table structures and constraints.

**Data Access Layer (Repository Pattern)**

To ensure a clean separation between business logic and data access, we will implement the **Repository Pattern**. Each major data model (e.g., `User`, `Content`) will have a corresponding repository class responsible for all its database operations.

Services will not contain any SQL code; they will only call methods on the repository classes.

**Example Repository Implementation:**

We will use the `asyncpg` library for high-performance, asynchronous communication with our PostgreSQL database.

```python
# File: app/db/repositories/base.py
import asyncpg

class BaseRepository:
    def __init__(self, conn: asyncpg.Connection):
        self._conn = conn

    # Generic methods can be defined here...

# File: app/db/repositories/user_repository.py
from .base import BaseRepository
from app.models.user import User # Pydantic model

class UserRepository(BaseRepository):
    async def get_by_email(self, email: str) -> User | None:
        record = await self._conn.fetchrow("SELECT * FROM users WHERE email = $1", email)
        return User(**record) if record else None

    async def update_subscription_status(self, user_id: str, status: str) -> None:
        await self._conn.execute(
            "UPDATE users SET subscription_status = $1 WHERE id = $2",
            status,
            user_id
        )

# How it's used in a service:
# File: app/services/subscription_service.py
class SubscriptionService:
    def __init__(self, user_repo: UserRepository = Depends()):
        self._user_repo = user_repo

    async def handle_webhook(self, ...):
        # ... logic to get user_id from webhook
        await self._user_repo.update_subscription_status(user_id, 'pro')
```

---
#### **Authentication and Authorization**

This section defines how our FastAPI service will secure its endpoints and verify a user's identity.

**Authentication Flow**

Our authentication strategy leverages Supabase as the primary identity provider. Our FastAPI service will not issue tokens itself; its role is to **validate** the JWTs (JSON Web Tokens) that are issued by Supabase Auth.

1.  A user logs in on the Next.js frontend. Supabase Auth provides the frontend with a JWT.
2.  When the frontend needs to call a protected endpoint on our FastAPI service, it includes this JWT in the `Authorization` header as a Bearer token.
3.  Our FastAPI service receives the request, extracts the token, and validates its signature using a shared secret from Supabase.
4.  If the token is valid, the request is processed. If not, a `401 Unauthorized` error is returned.

**Middleware/Guards (FastAPI Dependency)**

We will create a reusable dependency to handle token validation. This dependency can be added to any endpoint that requires an authenticated user.

```python
# File: app/api/v1/dependencies/auth.py
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
from app.core.config import settings # Where we store our secrets

# This scheme will extract the Bearer token from the Authorization header
reusable_oauth2 = HTTPBearer()

def get_current_user(token: HTTPAuthorizationCredentials = Depends(reusable_oauth2)):
    """
    A dependency to validate the JWT and return the user's info (payload).
    """
    try:
        # Decode the token using the secret from Supabase
        payload = jwt.decode(
            token.credentials,
            settings.SUPABASE_JWT_SECRET,
            algorithms=["HS256"]
        )
        # You can add more validation here, e.g., check user existence in DB
        
        # For now, we'll just return the token payload which contains user info
        return payload

    except jwt.PyJWTError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Could not validate credentials: {e}",
            headers={"WWW-Authenticate": "Bearer"},
        )

# How it's used in an endpoint:
# from app.api.v1.dependencies.auth import get_current_user
#
# @router.post("/some-protected-route")
# def protected_route(current_user: dict = Depends(get_current_user)):
#     user_id = current_user.get("sub") # 'sub' is the standard claim for user ID
#     return {"message": f"Hello user {user_id}!"}
```