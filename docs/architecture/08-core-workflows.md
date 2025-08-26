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