### **16. Testing Strategy**

We will adopt the "Testing Pyramid" model, which emphasizes a large base of fast unit tests, a smaller layer of integration tests, and a very small number of slow end-to-end tests.

#### **The Testing Pyramid**

```plaintext
      /      \
     /  E2E   \   (Playwright)
    /----------\
   /            \
  / Integration  \  (Pytest, React Testing Library)
 /----------------\
/                  \
/    Unit Tests    \ (Jest, Pytest)
--------------------
```

#### **Test Organization**

*   **Frontend Tests (`football-coaching-hub-frontend`):**
    *   **Unit Tests:** For pure logic (hooks, utils). Files will be named `*.test.ts` and live alongside the source code.
    *   **Component Tests:** For React components. Files will be named `*.test.tsx` and live alongside the component files. We will use **Jest** and **React Testing Library**.

*   **Backend Tests (`football-coaching-hub-backend`):**
    *   **Unit Tests (`/tests/unit`):** For testing services and business logic in isolation, with database and external APIs mocked. 
    *   **Integration Tests (`/tests/integration`):** For testing API endpoints against a real test database to ensure all layers work together correctly. We will use **Pytest**.

*   **End-to-End (E2E) Tests:**
    *   These tests will live in the frontend repository in a dedicated `/e2e` directory.
    *   They will test critical user flows by controlling a real browser. We will use **Playwright**.

#### **Test Examples**

**Frontend Component Test Example:**
```typescript
// src/components/features/content/LikeButton.test.tsx
import { render, screen, fireEvent } from '@testing-library/react';
import { LikeButton } from './LikeButton';

test('it calls the onLike handler when clicked', () => {
  const onLikeMock = jest.fn();
  render(<LikeButton initialLikeCount={5} isLiked={false} onLike={onLikeMock} />);

  const button = screen.getByRole('button');
  fireEvent.click(button);

  expect(onLikeMock).toHaveBeenCalledTimes(1);
});
```

**Backend API Test Example:**
```python
# tests/integration/test_auth_api.py
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register_user_success():
    response = client.post(
        "/api/v1/auth/register",
        json={"email": "test@example.com", "password": "a-strong-password"},
    )
    assert response.status_code == 201 # Or the relevant success code
```

**E2E Test Example:**
```typescript
// e2e/auth.spec.ts
import { test, expect } from '@playwright/test';

test('user can log in successfully', async ({ page }) => {
  await page.goto('/login');
  await page.fill('input[name="email"]', 'test@example.com');
  await page.fill('input[name="password"]', 'password123');
  await page.click('button[type="submit"]');

  // After successful login, user should be redirected to the homepage
  await expect(page).toHaveURL('/');
  // And we should see a welcome message or user avatar
  await expect(page.locator('text=Welcome, test@example.com')).toBeVisible();
});
```