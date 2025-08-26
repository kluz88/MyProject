### **4. Data Models**

#### **User**

**Purpose:** Represents a registered user in the system. This model stores authentication credentials and tracks the user's subscription status.

**Key Attributes:**
*   `id`: `UUID` - Unique identifier for the user (Primary Key).
*   `email`: `string` - The user's unique email address, used for login.
*   `password_hash`: `string` - The securely hashed password (never exposed to the client).
*   `subscription_status`: `enum` - The user's current subscription level (e.g., 'free', 'pro').
*   `created_at`: `timestamp` - The timestamp when the user account was created.

**TypeScript Interface**
```typescript
// File: packages/shared/types/user.ts
export interface User {
  id: string;
  email: string;
  subscription_status: 'free' | 'pro';
  created_at: string;
}
```

**Relationships**
*   **Has many:** `Likes`, `Comments`, `ForumTopics`, `ForumReplies`.

---
#### **Content**

**Purpose:** Represents a single piece of published content on the platform, which can be either an article or a video.

**Key Attributes:**
*   `id`: `UUID` - Unique identifier for the content (Primary Key).
*   `title`: `string` - The title of the content.
*   `body`: `text` - The main body for an article or the description for a video.
*   `type`: `enum` - The access tier for the content ('free' or 'pro').
*   `asset_url`: `string` (nullable) - The URL to the video file in File Storage. Null if it's an article.
*   `author_id`: `UUID` - Foreign key linking to the `User` who is the author.
*   `created_at`: `timestamp` - The timestamp when the content was published.
*   `updated_at`: `timestamp` - The timestamp when the content was last updated.

**TypeScript Interface**
```typescript
// File: packages/shared/types/content.ts
import { User } from './user';

export interface Content {
  id: string;
  title: string;
  body: string;
  type: 'free' | 'pro';
  asset_url?: string | null;
  author: User; // The author object can be expanded here
  created_at: string;
  updated_at: string;
  // For convenience, we might also include counts
  like_count: number;
  comment_count: number;
}
```

**Relationships**
*   **Belongs to:** `User` (as author).
*   **Has many:** `Likes`, `Comments`.

---
#### **Like**

**Purpose:** Represents a single "like" action from a user on a specific piece of content. This is a simple join table to record the association.

**Key Attributes:**
*   `id`: `UUID` - Unique identifier for the like (Primary Key).
*   `user_id`: `UUID` - Foreign key linking to the `User` who performed the action.
*   `content_id`: `UUID` - Foreign key linking to the `Content` that was liked.
*   `created_at`: `timestamp` - The timestamp when the like was created.
*   **Constraint:** A composite unique key on (`user_id`, `content_id`) must be enforced to ensure a user can only like a piece of content once.

**TypeScript Interface**
```typescript
// File: packages/shared/types/like.ts
export interface Like {
  id: string;
  user_id: string;
  content_id: string;
  created_at: string;
}
```

**Relationships**
*   **Belongs to:** `User`.
*   **Belongs to:** `Content`.

---
#### **Comment**

**Purpose:** Represents a single comment made by a user on a specific piece of content.

**Key Attributes:**
*   `id`: `UUID` - Unique identifier for the comment (Primary Key).
*   `body`: `text` - The content of the comment.
*   `user_id`: `UUID` - Foreign key linking to the `User` who wrote the comment.
*   `content_id`: `UUID` - Foreign key linking to the `Content` being commented on.
*   `created_at`: `timestamp` - The timestamp when the comment was created.
*   `updated_at`: `timestamp` - The timestamp when the comment was last edited.

**TypeScript Interface**
```typescript
// File: packages/shared/types/comment.ts
import { User } from './user';

export interface Comment {
  id: string;
  body: string;
  author: User; // The author object can be expanded here
  content_id: string;
  created_at: string;
  updated_at: string;
}
```

**Relationships**
*   **Belongs to:** `User` (as author).
*   **Belongs to:** `Content`.

---
#### **ForumTopic**

**Purpose:** Represents a single topic or thread of discussion initiated by a user in the community forum. It's the top-level container for a conversation.

**Key Attributes:**
*   `id`: `UUID` - Unique identifier for the topic (Primary Key).
*   `title`: `string` - The title of the discussion topic.
*   `body`: `text` - The initial post that starts the topic.
*   `author_id`: `UUID` - Foreign key linking to the `User` who created the topic.
*   `created_at`: `timestamp` - The timestamp when the topic was created.
*   `updated_at`: `timestamp` - The timestamp when the topic was last edited.

**TypeScript Interface**
```typescript
// File: packages/shared/types/forum.ts
import { User } from './user';

export interface ForumTopic {
  id: string;
  title: string;
  body: string;
  author: User;
  created_at: string;
  updated_at: string;
  // For convenience, we might also include counts
  reply_count: number;
}
```

**Relationships**
*   **Belongs to:** `User` (as author).
*   **Has many:** `ForumReplies`.

---
#### **ForumReply**

**Purpose:** Represents a single reply from a user within a specific forum topic.

**Key Attributes:**
*   `id`: `UUID` - Unique identifier for the reply (Primary Key).
*   `body`: `text` - The content of the reply.
*   `author_id`: `UUID` - Foreign key linking to the `User` who wrote the reply.
*   `topic_id`: `UUID` - Foreign key linking to the `ForumTopic` this reply belongs to.
*   `parent_reply_id`: `UUID` (nullable) - Foreign key to another `ForumReply` for nested/threaded replies.
*   `created_at`: `timestamp` - The timestamp when the reply was created.
*   `updated_at`: `timestamp` - The timestamp when the reply was last edited.

**TypeScript Interface**
```typescript
// File: packages/shared/types/forum.ts
import { User } from './user';

export interface ForumReply {
  id: string;
  body: string;
  author: User;
  topic_id: string;
  parent_reply_id?: string | null;
  created_at: string;
  updated_at: string;
}
```

**Relationships**
*   **Belongs to:** `User` (as author).
*   **Belongs to:** `ForumTopic`.
*   **Can belong to:** `ForumReply` (self-referencing relationship for threading).