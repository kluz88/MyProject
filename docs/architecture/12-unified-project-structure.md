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
```