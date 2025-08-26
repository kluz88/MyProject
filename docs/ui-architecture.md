# Football Coaching Hub Frontend Architecture Document

## Template and Framework Selection

The PRD explicitly states that the frontend will be a Next.js application in a separate repository. The project has already been initialized in `football-coaching-hub-frontend`. Therefore, no new starter template is needed. We will proceed with defining the architecture for the existing Next.js application.

---

## Frontend Tech Stack

| Category | Technology | Version | Purpose | Rationale |
| :--- | :--- | :--- | :--- | :--- |
| Framework | Next.js | ^14.2.4 | Full-stack React framework | Provides server-side rendering, routing, and a great developer experience. |
| UI Library | React | ^18.3.1 | Building user interfaces | The foundation of Next.js and the most popular UI library. |
| State Management | Zustand | ^4.5.2 | Global state management | A simple, fast, and scalable state management solution for React. |
| Routing | Next.js App Router | ^14.2.4 | File-based routing | The default routing solution in Next.js, which is powerful and easy to use. |
| Build Tool | Next.js (Webpack) | ^14.2.4 | Bundling and building | The default build tool in Next.js, which is highly optimized for performance. |
| Styling | Tailwind CSS | ^3.4.1 | Utility-first CSS framework | Allows for rapid UI development with a consistent design system. |
| Testing | Jest & React Testing Library | ^29.7.0 | Unit and component testing | The standard for testing React applications, focusing on user-centric testing. |
| Component Library | shadcn/ui | ^0.8.0 | Re-usable UI components | A collection of beautifully designed, accessible, and customizable components. |
| Form Handling | React Hook Form | ^7.51.5 | Managing form state and validation | A performant and easy-to-use library for handling forms in React. |
| Animation | Framer Motion | ^11.2.10 | Animations and transitions | A simple yet powerful animation library for React. |
| Dev Tools | ESLint & Prettier | ^9.5.0 | Code linting and formatting | Enforces consistent code style and catches common errors. |

---

## Project Structure

```plaintext
/src
├── /app
│   ├── /api                # API routes (for backend-for-frontend patterns)
│   ├── /(auth)             # Route group for authentication pages
│   │   ├── /login
│   │   │   └── page.tsx
│   │   └── /register
│   │       └── page.tsx
│   ├── /blog               # Example feature route for blog posts
│   │   └── page.tsx
│   ├── globals.css         # Global styles
│   ├── layout.tsx          # Root layout component
│   └── page.tsx            # Homepage component
├── /components
│   ├── /ui                 # Reusable, generic UI components (e.g., Button, Input from shadcn/ui)
│   └── /features           # Components specific to a feature slice
│       └── /auth
│           ├── LoginForm.tsx
│           └── RegisterForm.tsx
├── /lib                    # Helper functions, utilities, and library configurations
│   └── utils.ts
├── /hooks                  # Custom React hooks
│   └── use-auth.ts
├── /services               # API service layer for communicating with the backend
│   └── auth.service.ts
├── /stores                 # Global state management files (Zustand)
│   └── auth.store.ts
└── /types                  # TypeScript type definitions
    └── index.ts
```

---

## Component Standards

### Component Template

```typescript
import React from 'react';

/**
 * Define the props for the component using a TypeScript interface.
 * This ensures type safety and provides clear documentation for the component's API.
 */
interface ExampleComponentProps {
  /** A descriptive comment for the 'title' prop. */
  title: string;
  /** A descriptive comment for the 'onAction' callback prop. */
  onAction: () => void;
}

/**
 * A functional component that follows best practices.
 * - Uses React.FC to type the component.
 * - Destructures props for cleaner access.
 * - Includes a JSDoc comment to explain its purpose.
 *
 * @param {ExampleComponentProps} props - The props for the component.
 * @returns {JSX.Element} The rendered JSX element.
 */
const ExampleComponent: React.FC<ExampleComponentProps> = ({ title, onAction }) => {
  return (
    <div className="p-4 border rounded-lg">
      <h2 className="text-xl font-bold">{title}</h2>
      <button 
        onClick={onAction}
        className="mt-2 px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600"
      >
        Perform Action
      </button>
    </div>
  );
};

export default ExampleComponent;
```

### Naming Conventions

*   **Component Files & Names:** `PascalCase` (e.g., `PlayerProfile.tsx`, `RegisterForm.tsx`).
*   **Non-Component Files:** `kebab-case` (e.g., `auth.service.ts`, `use-media-query.ts`).
*   **Variables & Functions:** `camelCase` (e.g., `const userData = ...`, `function handleLogin() { ... }`).
*   **Custom Hooks:** Must start with the `use` prefix (e.g., `useAuth`, `useSettings`).
*   **TypeScript Interfaces/Types:** `PascalCase` (e.g., `interface UserProfile`, `type AuthState`). For component props, use the component name followed by `Props` (e.g., `ExampleComponentProps`).

---

## State Management

### Store Structure

```plaintext
/src
└── /stores
    ├── auth.store.ts       # Handles authentication state (user, token, status).
    ├── ui.store.ts         # Manages global UI state (e.g., theme, modal visibility).
    └── content.store.ts    # Caches and manages state for fetched content.
```

### State Management Template (Zustand)

```typescript
import { create } from 'zustand';

// Define the interface for the store's state properties.
interface AuthState {
  user: { id: string; email: string } | null;
  token: string | null;
  status: 'idle' | 'loading' | 'authenticated' | 'unauthenticated';
}

// Define the interface for the store's actions (functions that modify state).
interface AuthActions {
  login: (data: { user: AuthState['user']; token: string }) => void;
  logout: () => void;
  setLoading: () => void;
}

/**
 * Create the Zustand store for authentication.
 * It combines the state and actions into a single hook.
 */
const useAuthStore = create<AuthState & AuthActions>((set) => ({
  // Initial state
  user: null,
  token: null,
  status: 'idle',

  // Actions to modify the state
  setLoading: () => set({ status: 'loading' }),
  login: (data) => set({ user: data.user, token: data.token, status: 'authenticated' }),
  logout: () => set({ user: null, token: null, status: 'unauthenticated' }),
}));

export default useAuthStore;
```

---

## API Integration

### Service Template

```typescript
import { z } from 'zod';

const LoginResponseSchema = z.object({
  access_token: z.string(),
  token_type: z.literal('bearer'),
});

export type LoginResponse = z.infer<typeof LoginResponseSchema>;

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

export const login = async (email, password): Promise<LoginResponse> => {
  const response = await fetch(`${API_BASE_URL}/auth/login`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({
      username: email,
      password: password,
    }),
  });

  if (!response.ok) {
    throw new Error('Authentication failed.');
  }

  const data = await response.json();

  const validation = LoginResponseSchema.safeParse(data);
  if (!validation.success) {
    console.error('API Validation Error:', validation.error);
    throw new Error('Invalid response from server.');
  }

  return validation.data;
};
```

### API Client Configuration

```typescript
import useAuthStore from '@/stores/auth.store';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

export const authenticatedFetch = async (endpoint: string, options: RequestInit = {}): Promise<Response> => {
  const { token, logout } = useAuthStore.getState();

  const defaultHeaders = {
    'Content-Type': 'application/json',
    ...options.headers,
  };

  if (token) {
    defaultHeaders['Authorization'] = `Bearer ${token}`;
  }

  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers: defaultHeaders,
  });

  if (response.status === 401) {
    logout();
    throw new Error('Unauthorized');
  }

  return response;
};
```

---

## Routing

### Route Configuration

```plaintext
/src/app
├── /(auth)                 # Public auth pages (login, register)
│   ├── /login/page.tsx
│   └── /register/page.tsx
├── /(main)                 # Main application routes (most are protected)
│   ├── /dashboard/page.tsx # A protected route
│   ├── /profile/page.tsx   # Another protected route
│   └── layout.tsx          # Layout for protected routes, contains PrivateRoute wrapper
├── /layout.tsx             # Root layout
└── /page.tsx               # Public homepage
```

### Protected Route Implementation

```typescript
// src/app/(main)/layout.tsx

'use client';

import React, { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import useAuthStore from '@/stores/auth.store';

export default function MainAppLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const { status } = useAuthStore();
  const router = useRouter();

  useEffect(() => {
    if (status === 'unauthenticated') {
      router.replace('/login');
    }
  }, [status, router]);

  if (status !== 'authenticated') {
    return (
      <div className="flex h-screen items-center justify-center">
        <p>Loading...</p>
      </div>
    );
  }

  return <>{children}</>;
}
```

---

## Styling Guidelines

### Styling Approach

1.  **Utility Classes:** Apply Tailwind's utility classes directly in the JSX.
2.  **Component Encapsulation:** Create reusable components to encapsulate common style patterns.
3.  **Global Styles:** Use `src/app/globals.css` only for base styles (like CSS variables).
4.  **Configuration:** Manage all theme customizations in `tailwind.config.js`.

### Global Theme Variables

```javascript
// tailwind.config.js
/** @type {import('tailwindcss').Config} */
module.exports = {
  darkMode: ["class"],
  content: ["./src/**/*.{js,ts,jsx,tsx,mdx}"],
  theme: {
    extend: {
      colors: {
        border: "hsl(var(--border))",
        background: "hsl(var(--background))",
        foreground: "hsl(var(--foreground))",
        primary: {
          DEFAULT: "hsl(var(--primary))",
          foreground: "hsl(var(--primary-foreground))",
        },
        secondary: {
          DEFAULT: "hsl(var(--secondary))",
          foreground: "hsl(var(--secondary-foreground))",
        },
      },
    },
  },
  plugins: [require("tailwindcss-animate")],
};
```

```css
/* src/app/globals.css */
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  /* Light Mode */
  :root {
    --background: 0 0% 100%;
    --foreground: 222.2 84% 4.9%;
    --primary: 222.2 47.4% 11.2%;
    --primary-foreground: 210 40% 98%;
    --border: 214.3 31.8% 91.4%;
  }

  /* Dark Mode */
  .dark {
    --background: 222.2 84% 4.9%;
    --foreground: 210 40% 98%;
    --primary: 210 40% 98%;
    --primary-foreground: 222.2 47.4% 11.2%;
    --border: 217.2 32.6% 17.5%;
  }
}
```

---

## Testing Requirements

### Component Test Template

```typescript
import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import '@testing-library/jest-dom';
import LoginForm from './LoginForm';

jest.mock('@/services/auth.service', () => ({
  login: jest.fn(),
}));

describe('LoginForm', () => {
  it('should render email and password fields', () => {
    render(<LoginForm />);
    expect(screen.getByLabelText(/email/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/password/i)).toBeInTheDocument();
  });

  it('should call the login service on submission', async () => {
    const { login } = require('@/services/auth.service');
    login.mockResolvedValue({ access_token: 'fake-token' });

    render(<LoginForm />);

    fireEvent.change(screen.getByLabelText(/email/i), { target: { value: 'test@example.com' } });
    fireEvent.change(screen.getByLabelText(/password/i), { target: { value: 'password123' } });
    fireEvent.click(screen.getByRole('button', { name: /login/i }));

    await waitFor(() => {
      expect(login).toHaveBeenCalledWith('test@example.com', 'password123');
    });
  });
});
```

### Testing Best Practices

1.  **Unit Tests**: Test individual components and functions in isolation.
2.  **Integration Tests**: Test how multiple components work together.
3.  **E2E Tests**: Reserve for critical user flows later in the project.
4.  **Coverage Goals**: Aim for 80% code coverage.
5.  **Test Structure**: Follow the "Arrange-Act-Assert" pattern.
6.  **Mock Dependencies**: Always mock API calls, routing, and global state.

---

## Environment Configuration

Create a file named `.env.local` in the root of the `football-coaching-hub-frontend` directory.

```
# .env.local - This file is for local development and is not committed to Git.

# The public URL of your backend API
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

---

## Frontend Developer Standards

### Critical Coding Rules

1.  **Strict Typing Only:** Avoid `any`. Use `unknown` for safer type handling.
2.  **Single Responsibility:** Keep components focused on a single task.
3.  **Proper State Management:** Use local state (`useState`) by default. Use global state (Zustand) only when necessary.
4.  **No Hardcoded Secrets:** Use environment variables for all configuration.
5.  **Graceful Error Handling:** Handle API errors and display user-friendly messages.
6.  **Accessibility First:** Use semantic HTML and ensure keyboard accessibility.

### Quick Reference

| Category | Convention |
| :--- | :--- |
| **Commands** | `npm run dev`, `npm run build`, `npm run test` |
| **File Naming** | Components: `PascalCase.tsx`, Other files: `kebab-case.ts` |
| **Key Patterns** | Styling: Tailwind utility classes. API: Service layer. State: Zustand for global. |

---

## AI Prompt Generation

### Prompt for AI Frontend Tool (e.g., v0.dev)

```markdown
A modern and clean login form component for a "Football Coaching Hub" website. The component should be a card with a subtle border and shadow. Inside the card, include: a title "Welcome Back", an email input with a label, a password input with a label, a primary "Login" button, and a "Don't have an account? Sign Up" link below. The design should be minimalist and professional. Use a sans-serif font. Tech stack: React, Next.js, Tailwind CSS, shadcn/ui.
```

### Prompt for Developer Agent

```markdown
**Task: Implement Story 1.3 - Frontend Registration & Login**

**Context:** You are working on the "Football Coaching Hub" frontend. You MUST adhere to all standards in `docs/ui-architecture.md`.

**Requirements:** Create registration and login pages so a user can sign up and sign in.

**Acceptance Criteria:**
1.  `/register` page with email/password form exists.
2.  Registration form calls `POST /api/v1/auth/register` and redirects to login on success.
3.  Registration form shows errors for invalid input or existing email.
4.  `/login` page with email/password form exists.
5.  Login form calls `POST /api/v1/auth/login`, stores the JWT in the `auth.store.ts` Zustand store, and redirects to the homepage.
6.  Login form shows error for incorrect credentials.

**Implementation Plan:**
1.  Pages go in `/src/app/(auth)/`.
2.  Form components go in `/src/components/features/auth/`.
3.  Use `React Hook Form` for forms.
4.  API calls go in `/src/services/auth.service.ts`.
5.  Use `useAuthStore` for state.
6.  Style with Tailwind CSS and `shadcn/ui`.
7.  Write unit tests for form components, mocking dependencies.
```
