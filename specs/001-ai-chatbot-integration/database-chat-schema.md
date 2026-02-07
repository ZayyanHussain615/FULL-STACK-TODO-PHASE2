# Chat Database Schema Specification

**Feature**: AI Chatbot Integration
**Component**: Database Schema
**Created**: 2026-02-07
**Status**: Draft

## Overview

This specification defines the database schema extensions needed to support the AI chatbot functionality. These new models will integrate with the existing Phase II Todo application database structure while maintaining data persistence and integrity.

## Database Technology

- **Primary Database**: Neon PostgreSQL (existing in Phase II)
- **ORM**: SQLModel (existing in Phase II)
- **Connection Pooling**: As configured in existing backend

## New Database Models

### 1. Conversation Model

**Table Name**: `conversations`

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | UUID | PRIMARY KEY, NOT NULL, DEFAULT gen_random_uuid() | Unique identifier for the conversation |
| user_id | UUID | NOT NULL, FOREIGN KEY (references users.id) | Reference to the user who owns this conversation |
| created_at | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | When the conversation was initiated |
| updated_at | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | When the conversation was last updated |

**Indexes**:
- `idx_conversation_user_id`: Index on user_id for fast user lookup
- `idx_conversation_created_at`: Index on created_at for chronological ordering

**Constraints**:
- Foreign key relationship to users table for user_id
- Cascade delete should NOT be applied (preserve conversations when user exists)

### 2. Message Model

**Table Name**: `messages`

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | UUID | PRIMARY KEY, NOT NULL, DEFAULT gen_random_uuid() | Unique identifier for the message |
| user_id | UUID | NOT NULL, FOREIGN KEY (references users.id) | Reference to the user who sent/owns this message |
| conversation_id | UUID | NOT NULL, FOREIGN KEY (references conversations.id) | Reference to the conversation this message belongs to |
| role | VARCHAR(20) | NOT NULL, CHECK (role IN ('user', 'assistant', 'system')) | Role of the message sender (user, AI assistant, or system) |
| content | TEXT | NOT NULL | The actual message content |
| created_at | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | When the message was created |

**Indexes**:
- `idx_message_conversation_id`: Index on conversation_id for conversation retrieval
- `idx_message_user_id`: Index on user_id for user-based queries
- `idx_message_created_at`: Index on created_at for chronological ordering within conversations

**Constraints**:
- Foreign key relationship to conversations table
- Foreign key relationship to users table
- Content length maximum: 10,000 characters (to prevent abuse)

## Relationship Diagram

```
Users (1) ←→ (Many) Conversations (1) ←→ (Many) Messages
```

## Migration Strategy

### Initial Setup (Migration 1)
1. Create conversations table with all specified columns
2. Create indexes on conversations table
3. Create messages table with all specified columns
4. Create indexes on messages table
5. Establish foreign key relationships

### Data Integrity Considerations

1. **Referential Integrity**:
   - Messages must belong to existing conversations
   - Conversations must belong to existing users
   - No orphaned records allowed

2. **Access Control**:
   - Users can only access conversations associated with their user_id
   - Messages can only be accessed by the owner of the conversation
   - No cross-user data access allowed

3. **Data Retention**:
   - Implement soft-delete if needed rather than hard delete
   - Maintain audit trail of important operations
   - Preserve conversation history across system restarts

## Performance Requirements

1. **Query Performance**:
   - Retrieve conversation history for a user in under 500ms (95th percentile)
   - Insert new message into conversation in under 200ms (95th percentile)
   - Support up to 10,000 messages per conversation

2. **Storage Efficiency**:
   - Optimize for read-heavy workload (users frequently retrieving conversation history)
   - Compress large text content when appropriate
   - Archive old conversations if needed

## Security Considerations

1. **Data Encryption**:
   - Encrypt sensitive message content at rest if required
   - Use secure connections to database (SSL/TLS)

2. **Access Logging**:
   - Log access to conversation data for security auditing
   - Monitor for unusual access patterns

3. **SQL Injection Prevention**:
   - Use parameterized queries exclusively
   - Sanitize all user inputs before database operations

## Scalability Considerations

1. **Partitioning**:
   - Consider table partitioning by date for conversations and messages
   - Horizontal scaling strategies for high-volume deployments

2. **Caching**:
   - Cache frequently accessed conversation histories
   - Implement Redis or similar for session-level caching

## Backup and Recovery

1. **Backup Strategy**:
   - Include new tables in existing backup procedures
   - Ensure conversation data is backed up consistently

2. **Recovery Procedures**:
   - Test recovery of conversation data separately
   - Validate referential integrity after recovery

## Schema Evolution

1. **Future Extensibility**:
   -预留扩展字段以支持未来功能 (Reserve extension fields for future features)
   - Design for backward compatibility
   - Version control for schema changes

2. **Rollback Plans**:
   - Maintain rollback procedures for schema changes
   - Preserve data integrity during rollbacks

## Validation Requirements

1. **Data Validation**:
   - Validate user_id corresponds to existing user
   - Validate conversation_id corresponds to existing conversation
   - Validate role field contains allowed values
   - Validate content is not empty and within size limits

2. **Application Level Validation**:
   - Ensure JWT authentication before database operations
   - Verify user ownership of resources before access
   - Log validation failures for monitoring

## Monitoring and Observability

1. **Key Metrics**:
   - Query response times for conversation retrieval
   - Database connection pool utilization
   - Error rates for database operations

2. **Alerting**:
   - Set alerts for slow database queries (>1s)
   - Monitor for constraint violation errors
   - Track failed authentication attempts to database

This schema specification maintains compatibility with the existing Phase II Todo application while extending it with the necessary structures to support the AI chatbot functionality. The design emphasizes security, performance, and data integrity while enabling the stateless server architecture required by the system.