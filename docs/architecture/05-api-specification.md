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