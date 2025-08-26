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