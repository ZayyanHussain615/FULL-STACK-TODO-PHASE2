# Data Model: AI Chatbot Integration

**Feature**: AI Chatbot Integration
**Date**: 2026-02-07
**Modeler**: Claude

## Overview

This document defines the database entities and relationships required for the AI Chatbot Integration feature. It extends the existing Phase II Todo application data model while maintaining compatibility with the existing structure.

## Entity Definitions

### Conversation Entity

**Purpose**: Represents a conversation thread between a user and the AI assistant

**Fields**:
- `id` (UUID): Primary key, unique identifier for the conversation
- `user_id` (UUID): Foreign key to users table, identifies the conversation owner
- `created_at` (DateTime): Timestamp when the conversation was created
- `updated_at` (DateTime): Timestamp when the conversation was last updated

**Relationships**:
- One-to-Many: User → Conversation
- One-to-Many: Conversation → Message

**Validation Rules**:
- `user_id` must exist in users table
- `created_at` defaults to current timestamp
- `updated_at` updates on any modification
- Index on `user_id` for efficient user-based queries

**State Transitions**: N/A (immutable conversation ownership)

### Message Entity

**Purpose**: Represents an individual message within a conversation

**Fields**:
- `id` (UUID): Primary key, unique identifier for the message
- `user_id` (UUID): Foreign key to users table, identifies the message owner
- `conversation_id` (UUID): Foreign key to conversations table
- `role` (String(Enum)): 'user', 'assistant', or 'system' indicating message origin
- `content` (Text): The actual message content
- `created_at` (DateTime): Timestamp when the message was created

**Relationships**:
- One-to-Many: User → Message
- One-to-Many: Conversation → Message

**Validation Rules**:
- `user_id` must exist in users table
- `conversation_id` must exist in conversations table
- `role` must be one of ['user', 'assistant', 'system']
- `content` length limited to 10,000 characters
- `created_at` defaults to current timestamp
- Indexes on `conversation_id`, `user_id`, and `created_at` for efficient queries

**State Transitions**: N/A (messages are immutable once created)

### Extended Task Entity (Existing)

**Purpose**: Represents a todo item (extends existing Phase II Task model)

**Additional Fields for AI Integration**:
- `created_from_ai` (Boolean): Whether task was created via AI command
- `ai_command` (String): The original AI command that created this task

**Relationships**:
- One-to-Many: User → Task
- Many-to-One: Task → User (via user_id)

**Validation Rules**:
- Inherits all existing validation rules from Phase II
- `created_from_ai` defaults to False for manually created tasks
- `ai_command` optional, max length 500 characters

## Database Relationships

### Primary Relationships
```
User (1) ←→ (Many) Conversation (1) ←→ (Many) Message
User (1) ←→ (Many) Task
```

### Access Control
- All queries must include user_id filter to ensure data isolation
- Conversation access limited to owner user_id
- Message access limited to owner user_id
- Task access limited to owner user_id

## Indexing Strategy

### Conversation Table
- Primary index: `id` (PK)
- Secondary index: `user_id` for user-based queries
- Secondary index: `created_at` for chronological ordering

### Message Table
- Primary index: `id` (PK)
- Secondary index: `conversation_id` for conversation queries
- Secondary index: `user_id` for user-based queries
- Secondary index: `created_at` for chronological ordering
- Composite index: `conversation_id` + `created_at` for conversation timeline queries

### Task Table (Extended)
- Primary index: `id` (PK)
- Secondary index: `user_id` for user-based queries
- Secondary index: `created_at` for chronological ordering

## Migration Requirements

### Phase 1 Migration (Initial Setup)
1. Add `conversations` table with all specified fields
2. Add indexes for conversations table
3. Add `messages` table with all specified fields
4. Add indexes for messages table
5. Add optional fields to existing `tasks` table if needed
6. Update foreign key constraints to maintain referential integrity

### Validation Checks
- Verify existing Phase II data remains intact
- Confirm foreign key relationships work correctly
- Test user isolation constraints
- Verify indexing performance

## API Contracts

### Internal API (Service Layer)
- `create_conversation(user_id)` → Conversation object
- `get_conversation(conversation_id, user_id)` → Conversation object
- `get_messages(conversation_id, user_id)` → List of Message objects
- `create_message(conversation_id, user_id, role, content)` → Message object

### Database Access Patterns
- User-specific queries only (enforced by service layer)
- Paginated message retrieval for long conversations
- Bulk operations for analytics (future requirement)
- Transaction safety for atomic operations

## Constraints and Business Rules

### Data Integrity
- All entities must have a valid user_id linked to existing user
- Conversations and messages must be owned by existing users
- Referential integrity enforced at database level
- Cascade protections where needed to prevent orphaned records

### Access Control
- Row-level security through user_id filters
- Service-layer validation before database access
- Authentication required for all data access operations
- Cross-user access prevention at multiple levels

## Extension Points

### Future Enhancements
- Message reactions or metadata (like/dislike, tags)
- Conversation summaries and categorization
- File attachments to messages
- Threaded replies within conversations

### Analytics Support
- Activity tracking fields (viewed_at, last_read_message_id)
- Performance metrics (response_time, user_satisfaction)
- Usage analytics while preserving privacy

This data model provides a solid foundation for the AI Chatbot Integration while maintaining compatibility with the existing Phase II system and adhering to all constitutional requirements.