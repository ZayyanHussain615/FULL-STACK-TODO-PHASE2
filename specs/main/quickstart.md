# Todo AI Chatbot Integration - Quickstart Guide

## Prerequisites

Before implementing the Todo AI Chatbot Integration, ensure you have:

- Node.js 18+ (for frontend development)
- Python 3.11+ (for backend development)
- PostgreSQL database (or NeonDB connection)
- OpenAI API key
- Existing Todo application dependencies installed
- MCP Server framework installed

## Setup Instructions

### 1. Environment Configuration

First, add the following environment variables to your backend:

```bash
# Backend (.env)
OPENAI_API_KEY=your_openai_api_key_here
MCP_SERVER_PORT=8080
DATABASE_URL=postgresql://username:password@localhost:5432/todo_db
SECRET_KEY=your_secret_key_for_jwt
```

And for your frontend:

```bash
# Frontend (.env.local)
NEXT_PUBLIC_API_URL=http://localhost:8000
OPENAI_API_KEY=your_openai_api_key_here  # Only if client-side calls needed
```

### 2. Database Migration

Add the new tables to your database schema by creating the necessary migration files:

```sql
-- Create conversations table
CREATE TABLE conversations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id INTEGER NOT NULL,
    title VARCHAR(255),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    is_active BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Create messages table
CREATE TABLE messages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    conversation_id UUID NOT NULL,
    sender_type VARCHAR(10) CHECK (sender_type IN ('user', 'ai')),
    content TEXT NOT NULL,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    role VARCHAR(20) NOT NULL,
    metadata JSONB,
    FOREIGN KEY (conversation_id) REFERENCES conversations(id) ON DELETE CASCADE
);

-- Create chat_task_actions table
CREATE TABLE chat_task_actions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    message_id UUID NOT NULL,
    action_type VARCHAR(20) CHECK (action_type IN ('create', 'update', 'delete', 'query')),
    task_details JSONB,
    status VARCHAR(20) CHECK (status IN ('pending', 'completed', 'failed')) DEFAULT 'pending',
    result_message TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    FOREIGN KEY (message_id) REFERENCES messages(id) ON DELETE CASCADE
);
```

Create indexes for optimal performance:

```sql
-- Indexes
CREATE INDEX idx_conversations_user_id ON conversations(user_id);
CREATE INDEX idx_messages_conversation_id ON messages(conversation_id);
CREATE INDEX idx_messages_timestamp ON messages(timestamp);
CREATE INDEX idx_conversations_updated_at ON conversations(updated_at);
```

### 3. Backend Installation

Install required backend dependencies:

```bash
pip install openai fastapi sqlmodel python-multipart python-jose[cryptography] passlib[bcrypt] pydantic-settings uvicorn
```

### 4. Frontend Installation

Install required frontend dependencies:

```bash
npm install openai react-markdown remark-gfm
```

## Running the Application

### 1. Start the Backend Services

First, start the MCP tool server:

```bash
cd backend
python -m src.mcp_tools.tool_server
```

Then, start the main API server:

```bash
cd backend
uvicorn src.api.main:app --reload --port 8000
```

### 2. Start the Frontend

```bash
cd frontend
npm run dev
```

### 3. Access the Chat Interface

Navigate to `http://localhost:3000/dashboard/chat` to access the integrated chat interface.

## API Endpoints

### Chat Operations
- `POST /api/chat` - Send a message to the AI assistant
- `GET /api/conversations` - Retrieve user's conversation history
- `GET /api/conversations/{conversation_id}/messages` - Get messages for a specific conversation
- `POST /api/conversations` - Start a new conversation
- `DELETE /api/conversations/{conversation_id}` - Archive a conversation

### Request Format

To send a message to the chat API:

```json
{
  "message": "Add a task to buy groceries tomorrow",
  "conversation_id": "uuid-of-existing-conversation-or-null-for-new"
}
```

### Response Format

The API responds with:

```json
{
  "conversation_id": "uuid-of-conversation",
  "message": "Okay, I've added 'buy groceries' to your tasks for tomorrow.",
  "timestamp": "2023-12-01T10:00:00Z",
  "action_taken": {
    "type": "create_task",
    "task_id": "new-task-uuid",
    "status": "completed"
  }
}
```

## Troubleshooting

### Common Issues

1. **API Keys Not Working**: Verify that your OpenAI API key is correct and has sufficient permissions
2. **Database Connection Issues**: Check that your DATABASE_URL is properly configured
3. **Authentication Failures**: Ensure JWT tokens are properly set in request headers
4. **MCP Tool Unavailable**: Verify that the MCP tool server is running before starting the main API server

### Testing the Integration

You can test the chat functionality with curl:

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN_HERE" \
  -d '{"message": "Add a task to call mom tonight", "conversation_id": null}'
```

## Next Steps

1. Customize the AI assistant's behavior by modifying the agent orchestrator
2. Extend the MCP tools to support additional operations
3. Adjust the UI components to match your application's design
4. Add additional validation and error handling as needed