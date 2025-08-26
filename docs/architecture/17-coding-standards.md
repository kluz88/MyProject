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