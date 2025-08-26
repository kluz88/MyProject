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