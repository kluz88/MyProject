### **18. Error Handling Strategy**

#### **Standardized Error Response Format**

All errors returned by our FastAPI backend will follow a consistent JSON format. This allows the frontend to reliably parse and handle any API error.

```typescript
// The interface for a standard API error
interface ApiError {
  error: {
    code: string;      // A machine-readable error code, e.g., "USER_NOT_FOUND"
    message: string;   // A human-readable message
    details?: Record<string, any>; // Optional extra details
  };
}
```

#### **Backend Error Handling**

We will implement a custom exception handler middleware in FastAPI. This middleware will catch all exceptions, log them, and format the HTTP response to match our standardized error format.

**Example Exception Handler:**
```python
# File: app/main.py
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

class UserNotFoundException(Exception):
    pass

app = FastAPI()

@app.exception_handler(UserNotFoundException)
async def user_not_found_handler(request: Request, exc: UserNotFoundException):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={
            "error": {
                "code": "USER_NOT_FOUND",
                "message": "The requested user could not be found.",
            }
        },
    )
```

#### **Frontend Error Handling**

The frontend will use a combination of techniques to handle errors gracefully.

1.  **API Client:** Our `apiClient` will be updated to parse the structured error format from the backend.
2.  **React Query:** When using `useMutation` or `useQuery`, we will use the `onError` callback to catch API errors and display user-friendly notifications (e.g., a toast message).
3.  **Error Boundaries:** We will wrap major sections of our application in React Error Boundaries to catch unexpected rendering errors and display a fallback UI instead of a white screen of death.

#### **Error Flow Diagram**

This diagram shows the end-to-end flow when an error occurs.

```mermaid
sequenceDiagram
    participant BE as FastAPI Backend
    participant FE as Next.js Frontend
    participant UI as User Interface

    BE->>BE: An error occurs (e.g., UserNotFoundException)
    BE->>BE: Exception Handler Middleware catches it
    BE->>BE: Formats error into standard JSON response
    BE-->>FE: Sends HTTP 404 with JSON body
    activate FE
    FE->>FE: apiClient parses the structured error
    FE->>FE: React Query's onError callback is triggered
    FE->>UI: Displays a user-friendly toast: "User not found"
    deactivate FE
```