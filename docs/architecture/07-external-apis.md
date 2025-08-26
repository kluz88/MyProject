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