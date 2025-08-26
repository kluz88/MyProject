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