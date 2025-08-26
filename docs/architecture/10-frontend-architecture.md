### **10. Frontend Architecture**

#### **Component Architecture**

This defines how we will structure and build our React components.

**Component Organization**

We will adopt a hybrid approach, organizing components by both function and feature, which provides a good balance of reusability and clarity. The `src` directory will be structured as follows:

```plaintext
src/
├── app/                  # Next.js App Router: Routes and pages
├── components/
│   ├── ui/               # Reusable, generic UI elements (e.g., Button, Card from Shadcn)
│   ├── layout/           # Major layout components (e.g., Navbar, Footer, PageWrapper)
│   └── features/         # Components specific to a feature area
│       ├── auth/         # e.g., LoginForm.tsx, RegisterForm.tsx
│       ├── content/      # e.g., ContentDisplay.tsx, LikeButton.tsx
│       └── forum/        # e.g., ForumTopicList.tsx, CommentThread.tsx
├── hooks/                # Custom React hooks (e.g., useAuth.ts)
├── services/             # API client logic (see Frontend Services Layer)
├── stores/               # Zustand state management stores
└── utils/                # Utility functions
```

**Component Template**

All new components should follow this basic template for consistency.

```typescript
// Example: src/components/features/content/LikeButton.tsx
import { Button } from '@/components/ui/button';
import { Heart } from 'lucide-react';

interface LikeButtonProps {
  initialLikeCount: number;
  isLiked: boolean;
  onLike: () => void;
}

export const LikeButton = ({ initialLikeCount, isLiked, onLike }: LikeButtonProps) => {
  return (
    <Button variant="outline" onClick={onLike}>
      <Heart className={`mr-2 h-4 w-4 ${isLiked ? 'fill-red-500' : ''}`} />
      {initialLikeCount}
    </Button>
  );
};
```

---
#### **State Management Architecture**

We will use **Zustand** for global client-side state management, as defined in the Tech Stack. It's lightweight and requires minimal boilerplate.

**State Structure**

We will create separate stores (slices) for different domains of global state. This keeps our state organized and prevents a single store from becoming bloated. Stores will be located in the `src/stores/` directory.

**Example `authStore`:**
```typescript
// File: src/stores/authStore.ts
import { create } from 'zustand';
import { User } from '@/packages/shared/types/user'; // Assuming shared types

interface AuthState {
  user: User | null;
  isAuthenticated: boolean;
  setUser: (user: User | null) => void;
}

export const useAuthStore = create<AuthState>((set) => ({
  user: null,
  isAuthenticated: false,
  setUser: (user) => set({ user, isAuthenticated: !!user }),
}));
```

**State Management Patterns**

*   **Separate Stores for Separate Concerns:** We will create distinct stores for different parts of the application state (e.g., `authStore`, `uiStore` for modals/notifications).
*   **Distinguish Client vs. Server State:** This is a critical pattern.
    *   **Zustand is for Global Client State:** We will use it for state that is generated and managed on the client, such as UI state (e.g., "is the sidebar open?") and the current user's session.
    *   **React Query for Server State:** For data fetched from our API (e.g., content, comments, forum topics), we will use **TanStack Query (React Query)**. It excels at managing server state, handling caching, background re-fetching, and optimistic updates, which significantly simplifies data-fetching logic.

---
#### **Routing Architecture**

We will use the **Next.js App Router**, which is the standard for modern Next.js applications. It's a file-system-based router that lives in the `src/app` directory.

**Route Organization**

The core routes of the application, based on the PRD, will be structured as follows:

```plaintext
src/app/
├── page.tsx                # Home Page (shows list of content)
├── layout.tsx              # Root layout (with Navbar, Footer)
├── loading.tsx             # App-wide loading UI
│
├── login/
│   └── page.tsx            # Login page
├── register/
│   └── page.tsx            # Registration page
├── pricing/
│   └── page.tsx            # Subscription pricing page
│
├── content/
│   └── [id]/               # Dynamic route for a single content item
│       └── page.tsx
│
├── forum/
│   ├── page.tsx            # Main forum page (list of topics)
│   └── [topicId]/          # Dynamic route for a single forum topic
│       └── page.tsx
│
└── (protected)/            # Route group for protected pages
    ├── profile/
    │   └── page.tsx        # User's profile page
    └── layout.tsx          # Layout that enforces authentication
```

**Protected Route Pattern**

To protect routes like `/profile`, we will use a combination of a route group and middleware. The `(protected)` directory is a Next.js route group, which doesn't affect the URL path but allows us to apply a specific layout or logic to all routes within it.

We will create a `middleware.ts` file at the root level to check for an active user session before rendering pages in the `(protected)` group.

**Example `middleware.ts`:**
```typescript
// File: middleware.ts
import { createMiddlewareClient } from '@supabase/auth-helpers-nextjs';
import { NextResponse } from 'next/server';
import type { NextRequest } from 'next/server';

export async function middleware(req: NextRequest) {
  const res = NextResponse.next();
  const supabase = createMiddlewareClient({ req, res });
  const { 
    data: { session }, 
  } = await supabase.auth.getSession();

  // If no session and trying to access a protected route, redirect to login
  if (!session && req.nextUrl.pathname.startsWith('/profile')) {
    return NextResponse.redirect(new URL('/login', req.url));
  }

  return res;
}

// Define which paths the middleware should run on
export const config = {
  matcher: ['/profile/:path*'],
};
```

---
#### **Frontend Services Layer**

This layer is responsible for encapsulating all communication with our backend services (Supabase and the FastAPI service). Components will not make direct API calls; instead, they will call functions from this service layer. This makes our components cleaner and our data-fetching logic reusable and easier to manage.

**API Client Setup**

We'll have two main clients, located in `src/services/api/`.

**1. Supabase Client:** We will use the official Supabase client, configured for use in Next.js.

```typescript
// File: src/services/api/supabase/client.ts
import { createPagesBrowserClient } from '@supabase/auth-helpers-nextjs';

// This client is for use in client-side components
export const supabase = createPagesBrowserClient();
```

**2. FastAPI Client:** A simple wrapper around `fetch` for communicating with our custom backend.

```typescript
// File: src/services/api/fastapi/client.ts
import { useAuthStore } from '@/stores/authStore';

const getAuthToken = () => {
  // In a real app, this would get the JWT from the session
  return 'DUMMY_JWT'; 
};

const apiClient = async (endpoint: string, options: RequestInit = {}) => {
  const baseUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
  const headers = {
    'Content-Type': 'application/json',
    Authorization: `Bearer ${getAuthToken()}`,
    ...options.headers,
  };

  const response = await fetch(`${baseUrl}${endpoint}`, { ...options, headers });

  if (!response.ok) {
    throw new Error(`API call failed: ${response.statusText}`);
  }
  return response.json();
};

export default apiClient;
```

**Service Example**

Here is an example of a service file that uses these clients to provide content-related functions.

```typescript
// File: src/services/contentService.ts
import { supabase } from './api/supabase/client';
import apiClient from './api/fastapi/client';
import { Content } from '@/packages/shared/types/content';

export const contentService = {
  // Fetching directly from Supabase
  getAllContent: async (): Promise<Content[]> => {
    const { data, error } = await supabase.from('content').select('*');
    if (error) throw error;
    return data;
  },

  // Example of calling our custom FastAPI backend
  getFeaturedContent: async (): Promise<Content[]> => {
    // Assumes a custom endpoint exists on our FastAPI service
    return apiClient('/content/featured');
  },
};
```