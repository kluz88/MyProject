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