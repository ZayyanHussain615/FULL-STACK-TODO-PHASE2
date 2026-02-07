# Todo AI Chatbot Integration - Data Model

## Entities

### Conversation
Represents a single conversation thread between user and AI assistant.

**Fields**:
- `id` (UUID): Unique identifier for the conversation
- `user_id` (Integer): Foreign key linking to the user who owns the conversation (references existing User model)
- `title` (String, optional): Auto-generated title based on first message or topic
- `created_at` (DateTime): Timestamp when conversation was initiated
- `updated_at` (DateTime): Timestamp when conversation was last updated
- `is_active` (Boolean): Whether the conversation is currently active

**Relationships**:
- Belongs to one User (existing User model)
- Has many Messages (one-to-many relationship)

### Message
Represents a single message within a conversation.

**Fields**:
- `id` (UUID): Unique identifier for the message
- `conversation_id` (UUID): Foreign key linking to parent conversation
- `sender_type` (Enum: 'user' | 'ai'): Indicates if message is from user or AI assistant
- `content` (Text): The actual message content
- `timestamp` (DateTime): When the message was sent/received
- `role` (String): Role designation ('user' or 'assistant' for AI)
- `metadata` (JSON, optional): Additional data (intent, entities extracted, etc.)

**Relationships**:
- Belongs to one Conversation
- Belongs to one User (through conversation)

### ChatTaskAction
Represents actions taken by the AI assistant related to todo tasks.

**Fields**:
- `id` (UUID): Unique identifier for the action
- `message_id` (UUID): Foreign key linking to the triggering message
- `action_type` (Enum: 'create' | 'update' | 'delete' | 'query'): Type of task action
- `task_details` (JSON): Details about the task operation (title, description, due date, etc.)
- `status` (Enum: 'pending' | 'completed' | 'failed'): Execution status of the action
- `result_message` (Text, optional): Human-readable result of the action

**Relationships**:
- Belongs to one Message
- May reference existing Task model (for update/delete operations)

## Relationships and Constraints

### User Isolation
All entities maintain strict user isolation:
- Users can only access their own conversations (via user_id foreign key)
- Message access is constrained by conversation ownership
- ChatTaskAction access is constrained by parent message ownership

### Indexing Strategy
- `conversations.user_id`: Index for fast user-specific queries
- `messages.conversation_id`: Index for conversation message retrieval
- `messages.timestamp`: Index for chronological ordering
- `conversations.updated_at`: Index for conversation history views

## Validation Rules

### Conversation Validation
- Title (if provided) must be 1-100 characters
- User must exist in the system
- Cannot create conversation for inactive user

### Message Validation
- Content must be 1-5000 characters
- Sender_type must be either 'user' or 'ai'
- Must belong to valid conversation
- Timestamp cannot be in the future

### ChatTaskAction Validation
- Action type must be one of the allowed enum values
- Task details must match the action type (e.g., 'delete' shouldn't have title)
- Status transitions are valid (pending → completed/failed, but not completed → pending)

## State Transitions

### Conversation States
```
[Active] ↔ [Inactive]
```
- Created when user starts new conversation
- Set to inactive after period of inactivity (configurable)
- Reactivated when user sends new message

### Message Processing States
```
[Received] → [Processing] → [Processed] → [Delivered]
```
- Received: Message initially saved after validation
- Processing: AI is analyzing the message
- Processed: AI response generated
- Delivered: Response sent to client

### Action Execution States
```
[Pending] → [Executing] → [Completed/Failed]
```
- Pending: Action queued for execution
- Executing: Action is being processed against todo system
- Completed/Failed: Action finished with result

## Migration Requirements

### New Tables
1. `conversations` - Store conversation threads
2. `messages` - Store individual messages
3. `chat_task_actions` - Track AI-triggered task operations

### Modified Tables
1. Existing `users` table (no changes needed)
2. Existing `tasks` table (no changes needed, accessed via MCP tools)

### Indexes
1. Add indexes as specified above for performance
2. Ensure foreign key constraints are properly enforced