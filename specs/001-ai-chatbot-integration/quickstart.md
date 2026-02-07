# Quickstart Guide: AI Chatbot Integration

**Feature**: AI Chatbot Integration
**Date**: 2026-02-07
**Version**: 1.0.0

## Overview

This guide provides a quick introduction to setting up and running the AI Chatbot Integration for the Todo application. It covers the essential setup steps and initial configuration required to start developing and testing the chatbot functionality.

## Prerequisites

- Python 3.11+ installed
- Node.js 18+ installed
- PostgreSQL (or Neon PostgreSQL connection details)
- OpenAI API key
- Better Auth configured (from Phase II)
- Git for version control

## Environment Setup

### Backend Setup

1. **Install Python Dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Environment Variables**
   Create a `.env` file in the backend directory with the following:
   ```env
   DATABASE_URL="postgresql://username:password@localhost:5432/todo_app"
   OPENAI_API_KEY="your_openai_api_key_here"
   JWT_SECRET="your_jwt_secret_here"
   BETTER_AUTH_SECRET="your_better_auth_secret"
   ```

3. **Database Setup**
   ```bash
   # Run database migrations
   alembic upgrade head

   # Verify database connectivity
   python -c "from backend.src.database import engine; print('Database connected')"
   ```

### Frontend Setup

1. **Install Node Dependencies**
   ```bash
   cd frontend
   npm install
   ```

2. **Environment Variables**
   Create a `.env.local` file in the frontend directory:
   ```env
   NEXT_PUBLIC_API_BASE_URL="http://localhost:8000"
   NEXT_PUBLIC_OPENAI_API_KEY="your_openai_api_key_here"
   ```

## Running the Application

### Backend (FastAPI Server)

1. **Start the backend server:**
   ```bash
   cd backend
   uvicorn src.main:app --reload --port 8000
   ```

2. **Verify endpoints are running:**
   - Visit `http://localhost:8000/docs` to see the API documentation
   - Verify chat endpoint: `GET /api/{user_id}/chat` (after authentication)

### Frontend (Next.js App)

1. **Start the frontend server:**
   ```bash
   cd frontend
   npm run dev
   ```

2. **Access the application:**
   - Visit `http://localhost:3000` to access the frontend
   - Navigate to `/chat` to access the chatbot interface

## Key Development Commands

### Backend Commands
```bash
# Run backend tests
cd backend && pytest

# Run specific test file
cd backend && pytest tests/unit/test_chat_service.py

# Format code
cd backend && black src/

# Lint code
cd backend && flake8 src/
```

### Frontend Commands
```bash
# Run frontend tests
cd frontend && npm test

# Build for production
cd frontend && npm run build

# Format code
cd frontend && npm run format

# Lint code
cd frontend && npm run lint
```

## API Usage Example

### Using the Chat API

1. **Obtain authentication token** from Better Auth (existing Phase II flow)

2. **Make a chat request:**
   ```bash
   curl -X POST "http://localhost:8000/api/user-id-here/chat" \
     -H "Authorization: Bearer your-jwt-token" \
     -H "Content-Type: application/json" \
     -d '{"message": "Add a task to buy groceries tomorrow"}'
   ```

### Expected Response
```json
{
  "conversation_id": "uuid-string",
  "message": "I've added 'Buy groceries' to your todo list for tomorrow.",
  "timestamp": "2026-02-07T10:30:00Z",
  "tool_calls": [
    {
      "name": "add_task",
      "parameters": {
        "title": "Buy groceries",
        "due_date": "2026-02-08T00:00:00Z"
      }
    }
  ]
}
```

## MCP Server Setup

The MCP (Model Context Protocol) server handles the AI agent's database operations:

1. **Start MCP server separately:**
   ```bash
   cd backend
   python -m src.services.mcp_server
   ```

2. **The server exposes the following tools:**
   - `add_task`: Creates a new task
   - `list_tasks`: Lists existing tasks
   - `complete_task`: Marks a task as completed
   - `delete_task`: Deletes a task
   - `update_task`: Updates task properties

## Development Workflow

### Adding New Features

1. **Update specifications first** in `/specs/001-ai-chatbot-integration/`
2. **Implement backend logic** in `backend/src/services/`
3. **Add API endpoints** in `backend/src/api/`
4. **Update frontend components** in `frontend/src/components/`
5. **Write tests** in corresponding test directories
6. **Run all tests** to ensure nothing is broken

### Testing Strategy

1. **Unit tests** for individual functions and classes
2. **Integration tests** for API endpoints and service interactions
3. **Contract tests** to verify API contracts
4. **End-to-end tests** for complete user flows

## Common Issues & Solutions

### Authentication Issues
- Ensure JWT tokens are properly configured
- Verify Better Auth integration with existing Phase II setup
- Check that user_id in URL matches the authenticated user

### Database Connection Issues
- Verify PostgreSQL connection string in `.env`
- Run migrations: `alembic upgrade head`
- Check that Neon PostgreSQL credentials are correct

### OpenAI API Issues
- Verify API key is valid and has sufficient quota
- Check that the organization allows the required API usage
- Ensure network connectivity to OpenAI endpoints

### Frontend Integration Issues
- Verify API base URL configuration
- Check CORS settings in backend
- Confirm authentication headers are properly passed

## Architecture Overview

The AI Chatbot Integration follows these architectural principles:

1. **Stateless Design**: No server-side session storage; all conversation state in database
2. **MCP Tools**: AI agent interacts with database only through MCP tools
3. **JWT Authentication**: All requests require valid JWT tokens
4. **Clean Separation**: Frontend handles UI, backend handles business logic

## Next Steps

1. Review the detailed specifications in `/specs/001-ai-chatbot-integration/`
2. Explore API documentation at `/docs` when running the backend
3. Begin with the tasks defined in `tasks.md` for implementation
4. Join the development team communication channels for collaboration