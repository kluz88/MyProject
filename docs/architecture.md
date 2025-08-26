# Football Coaching Hub Fullstack Architecture Document

### **1. Introduction**

This document outlines the complete fullstack architecture for Football Coaching Hub, including backend systems, frontend implementation, and their integration. It serves as the single source of truth for AI-driven development, ensuring consistency across the entire technology stack.

This unified approach combines what would traditionally be separate backend and frontend architecture documents, streamlining the development process for modern fullstack applications where these concerns are increasingly intertwined.

---
### **2. High Level Architecture**

#### **Technical Summary**

The proposed architecture for the Football Coaching Hub is designed for rapid MVP development and future scalability. It features a **Next.js frontend** hosted on Vercel, leveraging its performance and SEO capabilities. The backend consists of a **FastAPI service** for custom business logic, augmented by **Supabase** for core services including the PostgreSQL database, user authentication, and file storage. This hybrid approach allows the frontend to interact directly with Supabase for standard operations (like auth and data fetching) while relying on the FastAPI service for specialized tasks. This structure directly supports the PRD's goal of a fast, stable, and feature-rich MVP.

#### **Platform and Infrastructure Choice**

**Recommended Platform:** Vercel + Supabase

*   **Vercel:** As the creators of Next.js, Vercel provides a seamless, highly-optimized, and continuous deployment experience for the frontend application.
*   **Supabase:** An open-source Firebase alternative that provides a suite of essential backend services out-of-the-box:
    *   **PostgreSQL Database:** A powerful, production-ready relational database.
    *   **Authentication:** Handles user sign-up, login, and management, directly integrating with the Next.js frontend.
    *   **File Storage:** For hosting video content and other assets.
*   **Rationale:** This combination is ideal for the project's 2-3 month MVP timeline. It dramatically reduces backend development time by providing pre-built, scalable solutions for common needs, allowing the FastAPI service to be lean and focused only on custom business logic that Supabase doesn't cover.

#### **Repository Structure**

*   **Structure:** Polyrepo
*   **Rationale:** As specified in the PRD, we will use separate Git repositories for the Next.js frontend and the FastAPI backend. This enforces a clean separation of concerns and allows for independent development, testing, and deployment cycles, which is beneficial for team velocity.

#### **High Level Architecture Diagram**

```mermaid
graph TD
    subgraph "User's Browser"
        A[Next.js Frontend on Vercel]
    end

    subgraph "Supabase Platform"
        C[PostgreSQL DB]
        D[Authentication]
        E[File Storage]
    end

    subgraph "Backend Services"
        F[FastAPI Backend for Custom Logic]
    end

    A -- "API calls for custom business logic" --> F;
    A -- "Directly interacts for Auth, Storage, and CRUD operations" --> D;
    A -- " " --> E;
    A -- " " --> C;
    F -- "Accesses database for complex queries/mutations" --> C;

```

#### **Architectural Patterns**

*   **Jamstack Architecture:** The frontend will be a modern Jamstack application, pre-rendering static pages where possible for maximum performance and scalability. *Rationale: Optimal performance and SEO, which is crucial for attracting new users.*
*   **Monolithic Services:** Both the frontend and backend will be developed as independent monoliths. *Rationale: As stated in the PRD, this simplifies development, testing, and deployment for the MVP.*
*   **Backend for Frontend (BFF) - Lite:** The FastAPI service will act as a lightweight BFF, providing specific, tailored endpoints for the Next.js frontend that Supabase's generic API might not efficiently support. *Rationale: This keeps the frontend clean while allowing for complex backend operations when needed.*
*   **Repository Pattern:** The FastAPI service will use the repository pattern to abstract database access logic. *Rationale: This improves testability and makes the service more maintainable and less coupled to the database schema.*

---
### **3. Tech Stack**

#### **Technology Stack Table**

| Category | Technology | Version | Purpose | Rationale |
| :--- | :--- | :--- | :--- | :--- |
| Frontend Language | TypeScript | latest | Type safety, developer experience | Standard for modern, scalable Next.js applications. |
| Frontend Framework | Next.js | latest | Fullstack React framework | Specified in PRD; excellent for performance, SEO, and developer experience. |
| UI Component Library | Shadcn/ui | latest | Composable and accessible UI components | A modern, non-prescriptive library that allows for building a custom look and feel quickly. |
| State Management | Zustand | latest | Lightweight global state management | Simple, unopinionated, and minimal boilerplate compared to Redux. Ideal for MVP speed. |
| Backend Language | Python | 3.11+ | General-purpose backend language | Specified in PRD; mature ecosystem for web development. |
| Backend Framework | FastAPI | latest | High-performance Python web framework | Specified in PRD; excellent for building fast, modern APIs with automatic docs. |
| API Style | REST | N/A | Client-server communication | A well-understood, flexible, and standard approach for web APIs. |
| Database | PostgreSQL | 15+ | Relational data storage | Provided by Supabase; powerful, reliable, and perfect for structured data. |
| Cache | N/A for MVP | N/A | In-memory data storage | Not required for the initial MVP but can be added later (e.g., Redis) if needed. |
| File Storage | Supabase Storage | N/A | Storing user-uploaded content (videos) | Integrated with the platform, provides a simple S3-like interface. |
| Authentication | Supabase Auth | N/A | User registration and session management | Handles all auth logic securely out-of-the-box, including social logins if needed. |
| Frontend Testing | Jest & RTL | latest | Unit & Component testing | React Testing Library (RTL) is the standard for testing Next.js components. |
| Backend Testing | Pytest | latest | Unit & Integration testing | The standard, powerful, and flexible testing framework for Python/FastAPI. |
| E2E Testing | Playwright | latest | End-to-end application testing | A modern, reliable, and fast framework for ensuring full-stack workflows are correct. |
| Build Tool | Next.js CLI | latest | Building and bundling the frontend | Natively integrated with the Next.js framework. |
| Bundler | Webpack 5 | N/A | JavaScript module bundling | Comes pre-configured and optimized with Next.js. |
| IaC Tool | N/A for MVP | N/A | Infrastructure as Code | Not required for MVP as Vercel and Supabase provide integrated deployment. |
| CI/CD | GitHub Actions | N/A | Continuous integration & deployment | Tightly integrated with GitHub, easy to set up separate workflows for FE and BE repos. |
| Monitoring | Sentry | latest | Error tracking & performance monitoring | Provides unified error tracking for both frontend and backend, crucial for MVP stability. |
| Logging | Vercel/Supabase Logs | N/A | Basic request and system logging | Sufficient for MVP; can be aggregated later with a tool like Logtail if needed. |
| CSS Framework | Tailwind CSS | latest | Utility-first CSS framework | Works seamlessly with Shadcn/ui and allows for rapid, custom styling. |

---
### **4. Data Models**

#### **User**

**Purpose:** Represents a registered user in the system. This model stores authentication credentials and tracks the user's subscription status.

**Key Attributes:**
*   `id`: `UUID` - Unique identifier for the user (Primary Key).
*   `email`: `string` - The user's unique email address, used for login.
*   `password_hash`: `string` - The securely hashed password (never exposed to the client).
*   `subscription_status`: `enum` - The user's current subscription level (e.g., 'free', 'pro').
*   `created_at`: `timestamp` - The timestamp when the user account was created.

**TypeScript Interface**
```typescript
// File: packages/shared/types/user.ts
export interface User {
  id: string;
  email: string;
  subscription_status: 'free' | 'pro';
  created_at: string;
}
```

**Relationships**
*   **Has many:** `Likes`, `Comments`, `ForumTopics`, `ForumReplies`.

---
#### **Content**

**Purpose:** Represents a single piece of published content on the platform, which can be either an article or a video.

**Key Attributes:**
*   `id`: `UUID` - Unique identifier for the content (Primary Key).
*   `title`: `string` - The title of the content.
*   `body`: `text` - The main body for an article or the description for a video.
*   `type`: `enum` - The access tier for the content ('free' or 'pro').
*   `asset_url`: `string` (nullable) - The URL to the video file in File Storage. Null if it's an article.
*   `author_id`: `UUID` - Foreign key linking to the `User` who is the author.
*   `created_at`: `timestamp` - The timestamp when the content was published.
*   `updated_at`: `timestamp` - The timestamp when the content was last updated.

**TypeScript Interface**
```typescript
// File: packages/shared/types/content.ts
import { User } from './user';

export interface Content {
  id: string;
  title: string;
  body: string;
  type: 'free' | 'pro';
  asset_url?: string | null;
  author: User; // The author object can be expanded here
  created_at: string;
  updated_at: string;
  // For convenience, we might also include counts
  like_count: number;
  comment_count: number;
}
```

**Relationships**
*   **Belongs to:** `User` (as author).
*   **Has many:** `Likes`, `Comments`.

---
#### **Like**

**Purpose:** Represents a single "like" action from a user on a specific piece of content. This is a simple join table to record the association.

**Key Attributes:**
*   `id`: `UUID` - Unique identifier for the like (Primary Key).
*   `user_id`: `UUID` - Foreign key linking to the `User` who performed the action.
*   `content_id`: `UUID` - Foreign key linking to the `Content` that was liked.
*   `created_at`: `timestamp` - The timestamp when the like was created.
*   **Constraint:** A composite unique key on (`user_id`, `content_id`) must be enforced to ensure a user can only like a piece of content once.

**TypeScript Interface**
```typescript
// File: packages/shared/types/like.ts
export interface Like {
  id: string;
  user_id: string;
  content_id: string;
  created_at: string;
}
```

**Relationships**
*   **Belongs to:** `User`.
*   **Belongs to:** `Content`.

---
#### **Comment**

**Purpose:** Represents a single comment made by a user on a specific piece of content.

**Key Attributes:**
*   `id`: `UUID` - Unique identifier for the comment (Primary Key).
*   `body`: `text` - The content of the comment.
*   `user_id`: `UUID` - Foreign key linking to the `User` who wrote the comment.
*   `content_id`: `UUID` - Foreign key linking to the `Content` being commented on.
*   `created_at`: `timestamp` - The timestamp when the comment was created.
*   `updated_at`: `timestamp` - The timestamp when the comment was last edited.

**TypeScript Interface**
```typescript
// File: packages/shared/types/comment.ts
import { User } from './user';

export interface Comment {
  id: string;
  body: string;
  author: User; // The author object can be expanded here
  content_id: string;
  created_at: string;
  updated_at: string;
}
```

**Relationships**
*   **Belongs to:** `User` (as author).
*   **Belongs to:** `Content`.

---
#### **ForumTopic**

**Purpose:** Represents a single topic or thread of discussion initiated by a user in the community forum. It's the top-level container for a conversation.

**Key Attributes:**
*   `id`: `UUID` - Unique identifier for the topic (Primary Key).
*   `title`: `string` - The title of the discussion topic.
*   `body`: `text` - The initial post that starts the topic.
*   `author_id`: `UUID` - Foreign key linking to the `User` who created the topic.
*   `created_at`: `timestamp` - The timestamp when the topic was created.
*   `updated_at`: `timestamp` - The timestamp when the topic was last edited.

**TypeScript Interface**
```typescript
// File: packages/shared/types/forum.ts
import { User } from './user';

export interface ForumTopic {
  id: string;
  title: string;
  body: string;
  author: User;
  created_at: string;
  updated_at: string;
  // For convenience, we might also include counts
  reply_count: number;
}
```

**Relationships**
*   **Belongs to:** `User` (as author).
*   **Has many:** `ForumReplies`.

---
#### **ForumReply**

**Purpose:** Represents a single reply from a user within a specific forum topic.

**Key Attributes:**
*   `id`: `UUID` - Unique identifier for the reply (Primary Key).
*   `body`: `text` - The content of the reply.
*   `author_id`: `UUID` - Foreign key linking to the `User` who wrote the reply.
*   `topic_id`: `UUID` - Foreign key linking to the `ForumTopic` this reply belongs to.
*   `parent_reply_id`: `UUID` (nullable) - Foreign key to another `ForumReply` for nested/threaded replies.
*   `created_at`: `timestamp` - The timestamp when the reply was created.
*   `updated_at`: `timestamp` - The timestamp when the reply was last edited.

**TypeScript Interface**
```typescript
// File: packages/shared/types/forum.ts
import { User } from './user';

export interface ForumReply {
  id: string;
  body: string;
  author: User;
  topic_id: string;
  parent_reply_id?: string | null;
  created_at: string;
  updated_at: string;
}
```

**Relationships**
*   **Belongs to:** `User` (as author).
*   **Belongs to:** `ForumTopic`.
*   **Can belong to:** `ForumReply` (self-referencing relationship for threading).

---
### **5. API Specification**

This specification defines the REST API for the Football Coaching Hub. The API is designed to be consumed by the Next.js frontend and any future clients.

```yaml
openapi: 3.0.0
info:
  title: "Football Coaching Hub API"
  version: "1.0.0"
  description: "The REST API for the Football Coaching Hub platform, providing resources for content, users, and community interaction."
servers:
  - url: "/api/v1"
    description: "API Base Path"

paths:
  /auth/register:
    post:
      summary: "Register a new user"
      tags:
        - "Authentication"
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: "object"
              properties:
                email:
                  type: "string"
                  format: "email"
                password:
                  type: "string"
                  minLength: 8
      responses:
        "201":
          description: "User created successfully"
        "400":
          description: "Invalid input (e.g., bad email, weak password)"
        "409":
          description: "User with this email already exists"

  /auth/login:
    post:
      summary: "Log in a user"
      tags:
        - "Authentication"
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: "object"
              properties:
                email:
                  type: "string"
                  format: "email"
                password:
                  type: "string"
      responses:
        "200":
          description: "Login successful"
          content:
            application/json:
              schema:
                type: "object"
                properties:
                  access_token:
                    type: "string"
                  token_type:
                    type: "string"
                    example: "bearer"
        "401":
          description: "Invalid credentials"

  /content:
    get:
      summary: "Get a list of all content"
      tags:
        - "Content"
      responses:
        "200":
          description: "A list of content items"
          # Response schema will be an array of Content objects

    post:
      summary: "Create a new content item (Admin only)"
      tags:
        - "Content"
      security:
        - bearerAuth: []
      responses:
        "201":
          description: "Content created successfully"
          # Response schema will be the new Content object

  /content/{contentId}/comments:
    get:
      summary: "Get all comments for a content item"
      tags:
        - "Comments"
      responses:
        "200":
          description: "A list of comments"
          # Response schema will be an array of Comment objects

    post:
      summary: "Create a new comment on a content item"
      tags:
        - "Comments"
      security:
        - bearerAuth: []
      responses:
        "201":
          description: "Comment created successfully"
          # Response schema will be the new Comment object

components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT

```

---
### **6. Components**

#### **Supabase Services**
*   **Responsibility:** Provides the core Backend-as-a-Service (BaaS) platform. It handles user authentication, provides the primary PostgreSQL database, and manages file storage for video assets. It is the foundational layer for our backend.
*   **Key Interfaces:** PostgreSQL API, GoTrue (Auth) API, Storage API.
*   **Dependencies:** None. It is the base platform.
*   **Technology Stack:** PostgreSQL, GoTrue, Supabase Storage.

#### **FastAPI Backend Service**
*   **Responsibility:** Implements all custom business logic that is not suitable for direct frontend-to-database interaction. This includes handling payment gateway webhooks (Stripe), performing complex database queries or transactions, and integrating with any future third-party services.
*   **Key Interfaces:** The REST API we defined in the previous section.
*   **Dependencies:** Supabase (for direct database access).
*   **Technology Stack:** Python, FastAPI.

#### **Next.js Frontend Application**
*   **Responsibility:** Renders the complete user interface for the web application. It manages all client-side state, handles user interactions, and communicates with the backend services (both Supabase and the FastAPI service) to fetch and mutate data.
*   **Key Interfaces:** The web UI presented to the user in their browser.
*   **Dependencies:** Supabase Services, FastAPI Backend Service.
*   **Technology Stack:** TypeScript, Next.js, React, Zustand, Shadcn/ui, Tailwind CSS.

---
### **7. External APIs**

#### **Stripe API**
*   **Purpose:** To process user payments for "Pro-Tier" subscriptions and manage subscription status.
*   **Documentation:** [https://stripe.com/docs/api](https://stripe.com/docs/api)
*   **Base URL(s):** `https://api.stripe.com`
*   **Authentication:** Secret API Key used for all backend API calls. A separate Webhook signing secret will be used to verify incoming webhooks from Stripe.
*   **Rate Limits:** Standard Stripe rate limits apply (e.g., 100 write operations/sec in live mode).

**Key Endpoints Used (by our backend):**
*   `POST /v1/checkout/sessions` - Our FastAPI service will call this endpoint to create a new, secure payment session when a user decides to subscribe.

**Key Webhooks Received (from Stripe):**
*   `checkout.session.completed` - Stripe will send this event to a dedicated webhook endpoint on our backend after a user successfully completes a payment. This is the primary mechanism for confirming a subscription.

**Integration Notes:**
The payment flow will be as follows:
1.  The user clicks "Subscribe" on our Next.js frontend.
2.  The frontend calls our FastAPI backend.
3.  Our backend calls Stripe's `POST /v1/checkout/sessions` endpoint to create a session and returns the session URL to the frontend.
4.  The frontend redirects the user to the Stripe-hosted checkout page.
5.  After payment, our backend will receive a `checkout.session.completed` webhook from Stripe, verify it, and then update the user's `subscription_status` in our database to 'pro'.

---
### **8. Core Workflows**

#### **New User Registration Flow**

This diagram shows the sequence of events when a new user registers for an account.

```mermaid
sequenceDiagram
    participant B as User's Browser
    participant F as Next.js Frontend
    participant SA as Supabase Auth

    B->>F: Enters email & password, clicks "Register"
    activate F
    F->>SA: Calls supabase.auth.signUp({ email, password })
    activate SA
    SA-->>F: Returns success response with user object
    deactivate SA
    F->>B: Redirects user to the /login page
    deactivate F

```

#### **Posting a Comment Flow**

This diagram illustrates how a logged-in user adds a new comment to a piece of content.

```mermaid
sequenceDiagram
    participant B as User's Browser
    participant F as Next.js Frontend
    participant SD as Supabase DB

    B->>F: User types comment and clicks "Submit"
    activate F
    F->>SD: Calls supabase.from('comments').insert({ body, user_id, content_id })
    activate SD
    SD-->>F: Returns the newly created comment object
    deactivate SD
    F->>B: Updates UI to display the new comment
    deactivate F
```

#### **User Subscription Flow**

This diagram shows the end-to-end process for a user subscribing to the "Pro-Tier". It involves a client-side redirect to Stripe and a server-side webhook to confirm payment.

```mermaid
sequenceDiagram
    participant B as User's Browser
    participant F as Next.js Frontend
    participant BE as FastAPI Backend
    participant S as Stripe API
    participant SD as Supabase DB

    B->>F: User clicks "Subscribe"
    activate F
    F->>BE: POST /api/v1/subscriptions/create-checkout
    activate BE
    BE->>S: Calls Stripe to create a checkout session
    activate S
    S-->>BE: Returns session URL
    deactivate S
    BE-->>F: Returns session URL to frontend
    deactivate BE
    F->>B: Redirects browser to Stripe's checkout page
    deactivate F

    Note over B,S: User completes payment on Stripe's site.

    S->>BE: Stripe sends 'checkout.session.completed' webhook
    activate BE
    BE->>BE: Verifies webhook signature
    BE->>SD: Updates user's subscription_status to 'pro'
    activate SD
    SD-->>BE: Confirms user record updated
    deactivate SD
    BE-->>S: Returns 200 OK to acknowledge webhook
    deactivate BE

```

---
### **9. Database Schema**

This SQL script defines the complete schema for the Football Coaching Hub database.

```sql
-- Create custom ENUM types for status fields
CREATE TYPE subscription_status_enum AS ENUM ('free', 'pro');
CREATE TYPE content_type_enum AS ENUM ('free', 'pro');

-- Table for Users
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    subscription_status subscription_status_enum NOT NULL DEFAULT 'free',
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Table for Content (Articles/Videos)
CREATE TABLE content (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title TEXT NOT NULL,
    body TEXT,
    type content_type_enum NOT NULL DEFAULT 'free',
    asset_url TEXT,
    author_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX idx_content_author ON content(author_id);

-- Table for Likes on Content
CREATE TABLE likes (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    content_id UUID NOT NULL REFERENCES content(id) ON DELETE CASCADE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    UNIQUE (user_id, content_id) -- Ensures a user can only like content once
);
CREATE INDEX idx_likes_user ON likes(user_id);
CREATE INDEX idx_likes_content ON likes(content_id);

-- Table for Comments on Content
CREATE TABLE comments (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    body TEXT NOT NULL,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    content_id UUID NOT NULL REFERENCES content(id) ON DELETE CASCADE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX idx_comments_user ON comments(user_id);
CREATE INDEX idx_comments_content ON comments(content_id);

-- Table for Forum Topics
CREATE TABLE forum_topics (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    author_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX idx_forum_topics_author ON forum_topics(author_id);

-- Table for Forum Replies
CREATE TABLE forum_replies (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    body TEXT NOT NULL,
    author_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    topic_id UUID NOT NULL REFERENCES forum_topics(id) ON DELETE CASCADE,
    parent_reply_id UUID REFERENCES forum_replies(id) ON DELETE CASCADE, -- For threaded replies
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX idx_forum_replies_author ON forum_replies(author_id);
CREATE INDEX idx_forum_replies_topic ON forum_replies(topic_id);

```

---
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

---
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

---
### **12. Unified Project Structure**

#### **Frontend Repository (`football-coaching-hub-frontend`)**

This repository contains the entire Next.js application.

```plaintext
/
├── .github/
│   └── workflows/
│       └── deploy-to-vercel.yaml   # CI/CD pipeline for Vercel
├── .vscode/                        # VSCode settings
├── public/                         # Static assets (images, fonts)
├── src/
│   ├── app/                      # Next.js App Router (as defined previously)
│   ├── components/               # React components (ui, layout, features)
│   ├── hooks/                    # Custom React hooks
│   ├── services/                 # API service layer
│   ├── stores/                   # Zustand state stores
│   ├── styles/                   # Global styles
│   └── utils/                    # Utility functions
├── .env.local.example              # Example environment variables
├── .eslintrc.json                  # ESLint configuration
├── .gitignore
├── middleware.ts                   # Authentication middleware
├── next.config.js                  # Next.js configuration
├── package.json
├── postcss.config.js               # PostCSS configuration (for Tailwind)
├── tailwind.config.ts              # Tailwind CSS configuration
└── tsconfig.json                   # TypeScript configuration
```

#### **Backend Repository (`football-coaching-hub-backend`)**

This repository contains the entire FastAPI application.

```plaintext
/
├── .github/
│   └── workflows/
│       └── deploy-to-flyio.yaml    # CI/CD pipeline for deployment (e.g., to Fly.io)
├── .vscode/
├── app/
│   ├── __init__.py
│   ├── main.py                     # FastAPI app instantiation
│   ├── api/
│   │   └── v1/
│   │       ├── api.py              # Main v1 router
│   │       └── endpoints/          # API route definitions
│   │           └── ...
│   ├── core/
│   │   └── config.py               # Configuration settings
│   ├── db/
│   │   ├── repositories/           # Repository pattern implementations
│   │   └── session.py              # DB session management
│   ├── models/                     # Pydantic schemas
│   └── services/                   # Business logic services
├── tests/                          # Pytest test suite
├── .env.example                    # Example environment variables
├── .gitignore
├── Dockerfile                      # Container definition for deployment
├── poetry.lock
└── pyproject.toml                  # Project dependencies (Poetry)

---
### **13. Development Workflow**

#### **Local Development Setup**

**Prerequisites**

Before starting, developers must have the following installed:
*   Node.js (v18 or later)
*   Python (v3.11 or later) & Poetry
*   Git

**Initial Setup**

1.  **Clone Repositories:**
    ```bash
    git clone <frontend_repo_url>
    git clone <backend_repo_url>
    ```
2.  **Install Frontend Dependencies:**
    ```bash
    cd football-coaching-hub-frontend
    npm install
    ```
3.  **Install Backend Dependencies:**
    ```bash
    cd ../football-coaching-hub-backend
    poetry install
    ```
4.  **Configure Environment:**
    *   Create a Supabase project to get the required API keys and database URL.
    *   In the frontend repo, copy `.env.local.example` to `.env.local` and add your Supabase keys.
    *   In the backend repo, copy `.env.example` to `.env` and add your Supabase and Stripe keys.

**Development Commands**

The frontend and backend applications are run independently in separate terminal sessions.

*   **Start Frontend Dev Server:**
    ```bash
    # In football-coaching-hub-frontend directory
    npm run dev
    ```
*   **Start Backend Dev Server:**
    ```bash
    # In football-coaching-hub-backend directory
    poetry run uvicorn app.main:app --reload
    ```

#### **Environment Configuration**

**Required Environment Variables**

*   **Frontend (`.env.local`):**
    ```bash
    # Public URL for your Supabase project
    NEXT_PUBLIC_SUPABASE_URL=...
    # Public "anon" key for your Supabase project
    NEXT_PUBLIC_SUPABASE_ANON_KEY=...
    ```
*   **Backend (`.env`):**
    ```bash
    # Connection string for your Supabase database
    DATABASE_URL=postgres://...
    # JWT Secret from your Supabase project's auth settings
    SUPABASE_JWT_SECRET=...
    # Your secret API key from Stripe
    STRIPE_SECRET_KEY=...
    # Your webhook signing secret from Stripe
    STRIPE_WEBHOOK_SECRET=...
    ```

---
### **14. Deployment Architecture**

#### **Deployment Strategy**

We will deploy the frontend and backend independently, which is a key advantage of our polyrepo structure.

*   **Frontend Deployment:**
    *   **Platform:** **Vercel**
    *   **Build Command:** `next build` (handled automatically by Vercel)
    *   **Output Directory:** `.next` (handled automatically by Vercel)
    *   **CDN/Edge:** Vercel's global Edge Network will be used automatically to ensure fast load times for users worldwide.

*   **Backend Deployment:**
    *   **Platform:** **Fly.io**
    *   **Deployment Method:** We will deploy the FastAPI application as a **Docker container** using the `Dockerfile` in the backend repository.
    *   **Rationale for Fly.io:** It's a modern platform designed for deploying containerized applications close to users. It's simple to use, has a generous free tier, and is well-suited for FastAPI applications.

#### **CI/CD Pipeline**

We will use **GitHub Actions** to automate our deployment process. A workflow will be configured in each repository to deploy automatically when code is pushed to the `main` branch.

**Example Frontend Pipeline (`.github/workflows/deploy-to-vercel.yaml`):**
```yaml
name: Deploy Frontend to Vercel
on:
  push:
    branches:
      - main
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v3
      - name: Deploy to Vercel
        uses: amondnet/vercel-action@v20
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.VERCEL_ORG_ID }}
          vercel-project-id: ${{ secrets.VERCEL_PROJECT_ID }}
```
*A similar pipeline will be created in the backend repository using the official `flyctl` action to deploy the Docker container to Fly.io.*

#### **Environments**

We will maintain three distinct environments to ensure a stable production application.

| Environment | Frontend URL | Backend URL | Purpose |
| :--- | :--- | :--- | :--- |
| **Development** | `http://localhost:3000` | `http://localhost:8000` | Local developer machines. |
| **Staging** | `*-username.vercel.app` | `app-name-staging.fly.dev` | Vercel creates automatic Preview Deployments for every PR. We will maintain a dedicated staging app on Fly.io for the backend. Used for pre-production testing. |
| **Production** | `(custom domain)` | `app-name.fly.dev` | The live application available to all users. |

---
### **15. Security and Performance**

#### **Security Requirements**

*   **Frontend Security:**
    *   **Content Security Policy (CSP):** We will configure Vercel to send strict CSP headers to prevent Cross-Site Scripting (XSS) and other injection attacks.
    *   **XSS Prevention:** Next.js with React automatically escapes data rendered in JSX, providing a strong primary defense against XSS. We will avoid using `dangerouslySetInnerHTML`.
    *   **Secure Token Storage:** The `@supabase/auth-helpers-nextjs` library will be used to store JWTs in secure, httpOnly cookies, which are not accessible to client-side JavaScript.

*   **Backend Security:**
    *   **Input Validation:** All incoming data will be validated using Pydantic models in FastAPI, which automatically rejects any request that doesn't conform to the expected schema.
    *   **Rate Limiting:** We will implement rate limiting on sensitive endpoints (like login and registration) using a middleware like `slowapi` to prevent brute-force attacks.
    *   **CORS Policy:** The FastAPI service will be configured with a strict Cross-Origin Resource Sharing (CORS) policy to only accept requests from our authorized frontend domain.

*   **Authentication Security:**
    *   **Password Policy:** We will rely on Supabase Auth's built-in, secure password policies.
    *   **Secrets Management:** All secrets (API keys, JWT secrets) will be managed via environment variables and will never be hardcoded in the source code. GitHub repository secrets will be used for CI/CD workflows.

#### **Performance Optimization**

*   **Frontend Performance:**
    *   **Loading Strategy:** We will leverage Next.js's rendering strategies:
        *   **Static Site Generation (SSG):** For marketing pages and content that doesn't change often.
        *   **Server-Side Rendering (SSR):** For dynamic pages that require fresh data on every request.
        *   **Lazy Loading:** Large components and libraries will be lazy-loaded using `next/dynamic` to reduce initial bundle sizes.
    *   **Image Optimization:** We will use the built-in `next/image` component to automatically optimize, resize, and serve images in modern formats like WebP.
    *   **Caching:** Vercel's Edge Network will automatically cache static assets. For API data, we will use React Query's caching capabilities to reduce redundant requests.

*   **Backend Performance:**
    *   **Response Time Target:** We will aim for a p95 response time of under 200ms for all common API endpoints.
    *   **Database Optimization:** We will rely on the indexes defined in our database schema to ensure efficient queries. For any slow queries identified during testing, we will use `EXPLAIN ANALYZE` to debug and optimize them.
    *   **Asynchronous Operations:** The use of `async/await` throughout our FastAPI and `asyncpg` code ensures that the service can handle many concurrent requests without being blocked by I/O operations.

---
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

---
### **17. Coding Standards**

#### **Critical Fullstack Rules**

*   **Strictly Typed:** All new code must be strictly typed. Use TypeScript's `strict` mode in `tsconfig.json` and Python's type hints for all function signatures.
*   **Centralized Configuration:** Never access environment variables directly (e.g., `process.env.VAR`). All environment variables must be accessed through a central configuration object (e.g., in `app/core/config.py` or a frontend equivalent) to ensure they are validated and typed.
*   **Use the Service Layer:** UI components (frontend) and API routes (backend) should be as simple as possible. All business logic, data manipulation, and API calls must be placed in the appropriate service layer function.
*   **No Magic Strings:** Use named constants for repeated, critical string values like route paths, event names, or local storage keys.
*   **Structured Error Handling:** All API endpoints must use a standardized error handling mechanism to return consistent, structured error responses. Do not leak raw exceptions or stack traces to the client.

#### **Naming Conventions**

| Element | Convention | Example |
| :--- | :--- | :--- |
| React Components | `PascalCase` | `UserProfile.tsx` |
| React Hooks | `useCamelCase` | `useAuth.ts` |
| API Routes | `kebab-case` | `/api/v1/forum-topics` |
| Database Tables/Columns | `snake_case` | `forum_topics`, `author_id` |
| Python Code | `snake_case` | `def get_user_by_id():` |
| TypeScript Code | `camelCase` | `function getUserById() {}` |

---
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

---
### **19. Monitoring and Observability**

#### **Monitoring Stack**

We will use a combination of platform-provided tools and a dedicated application monitoring service to get a complete picture of our system's health.

*   **Frontend Monitoring:** **Vercel Analytics** will be used to track real-user traffic, page views, and Core Web Vitals.
*   **Backend Monitoring:** **Fly.io Metrics** will be used to monitor the health of our backend container, including CPU and memory usage.
*   **Error Tracking:** **Sentry** will be our centralized error tracking platform. It will be integrated with both the Next.js frontend and the FastAPI backend to capture, aggregate, and alert on all application errors.
*   **Performance Monitoring:** **Sentry** will also be used for performance monitoring, tracing transactions from the frontend through to the backend to help us identify and diagnose performance bottlenecks.

#### **Key Metrics to Watch**

We will focus on a few key metrics to gauge the health and performance of our application.

*   **Frontend Metrics:**
    *   **Core Web Vitals (LCP, INP, CLS):** To ensure a good user experience.
    *   **JavaScript Error Rate:** To quickly identify and fix client-side bugs.
    *   **API Latency (Client-side):** To understand how long users are waiting for data.

*   **Backend Metrics:**
    *   **API Error Rate (5xx %):** The percentage of requests that result in a server error. This is a critical indicator of application health.
    *   **API Latency (p95):** The 95th percentile response time for our API endpoints. This helps us ensure the backend is performing well for the vast majority of users.
    *   **Database Performance:** We will monitor query performance and resource utilization directly from the Supabase dashboard.

```