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