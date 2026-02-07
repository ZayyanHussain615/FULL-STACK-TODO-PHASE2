# MCP Tools API Specification

**Feature**: AI Chatbot Integration
**Component**: MCP Tool Server
**Created**: 2026-02-07
**Status**: Draft

## Overview

This specification defines the MCP (Model Context Protocol) tools that the AI agent will use to interact with the todo management system. These tools provide a standardized interface for the AI to perform operations on behalf of users.

## Security Requirements

- All tools MUST validate that the operation is performed by the authenticated user
- All tools MUST enforce user data isolation
- All tools MUST use structured responses with appropriate error handling
- All tools MUST operate through SQLModel ORM

## MCP Tools Specification

### 1. add_task

**Purpose**: Creates a new task in the user's todo list

**Request Parameters**:
- `user_id` (string): The ID of the authenticated user
- `title` (string): The title/description of the task
- `description` (string, optional): Additional details about the task
- `due_date` (string, optional): Due date for the task (ISO 8601 format)

**Response**:
```json
{
  "success": true,
  "task_id": "string",
  "message": "Task created successfully"
}
```

**Error Response**:
```json
{
  "success": false,
  "error": "string",
  "message": "Descriptive error message"
}
```

**Validation**:
- User ownership must be verified
- Title must not exceed 255 characters
- Due date must be in the future if provided

### 2. list_tasks

**Purpose**: Retrieves the user's current tasks

**Request Parameters**:
- `user_id` (string): The ID of the authenticated user
- `status` (string, optional): Filter by task status ('all', 'pending', 'completed')
- `limit` (integer, optional): Maximum number of tasks to return (default: 50, max: 100)
- `offset` (integer, optional): Number of tasks to skip (for pagination)

**Response**:
```json
{
  "success": true,
  "tasks": [
    {
      "id": "string",
      "title": "string",
      "description": "string",
      "status": "pending|completed",
      "created_at": "ISO 8601 datetime",
      "updated_at": "ISO 8601 datetime",
      "due_date": "ISO 8601 datetime (optional)"
    }
  ],
  "total_count": integer,
  "message": "Tasks retrieved successfully"
}
```

**Error Response**:
```json
{
  "success": false,
  "error": "string",
  "message": "Descriptive error message"
}
```

**Validation**:
- User ownership must be verified
- Limit must be between 1 and 100

### 3. complete_task

**Purpose**: Marks a task as completed

**Request Parameters**:
- `user_id` (string): The ID of the authenticated user
- `task_id` (string): The ID of the task to complete

**Response**:
```json
{
  "success": true,
  "task_id": "string",
  "message": "Task completed successfully"
}
```

**Error Response**:
```json
{
  "success": false,
  "error": "string",
  "message": "Descriptive error message"
}
```

**Validation**:
- User ownership must be verified
- Task must exist and belong to the user
- Task must not already be completed

### 4. delete_task

**Purpose**: Removes a task from the user's todo list

**Request Parameters**:
- `user_id` (string): The ID of the authenticated user
- `task_id` (string): The ID of the task to delete

**Response**:
```json
{
  "success": true,
  "task_id": "string",
  "message": "Task deleted successfully"
}
```

**Error Response**:
```json
{
  "success": false,
  "error": "string",
  "message": "Descriptive error message"
}
```

**Validation**:
- User ownership must be verified
- Task must exist and belong to the user

### 5. update_task

**Purpose**: Modifies an existing task's properties

**Request Parameters**:
- `user_id` (string): The ID of the authenticated user
- `task_id` (string): The ID of the task to update
- `title` (string, optional): New title for the task
- `description` (string, optional): New description for the task
- `due_date` (string, optional): New due date for the task (ISO 8601 format)
- `status` (string, optional): New status ('pending', 'completed')

**Response**:
```json
{
  "success": true,
  "task_id": "string",
  "message": "Task updated successfully"
}
```

**Error Response**:
```json
{
  "success": false,
  "error": "string",
  "message": "Descriptive error message"
}
```

**Validation**:
- User ownership must be verified
- Task must exist and belong to the user
- At least one field must be provided for update
- Due date must be in the future if provided

## Common Error Types

- `AUTHENTICATION_ERROR`: Provided user_id doesn't match authenticated user
- `PERMISSION_DENIED`: User attempting to access another user's data
- `VALIDATION_ERROR`: Request parameters failed validation
- `RESOURCE_NOT_FOUND`: Requested task doesn't exist
- `SERVER_ERROR`: Internal server error occurred
- `RATE_LIMIT_EXCEEDED`: Too many requests from the user

## Response Format Consistency

All MCP tools MUST follow the same response structure with:

- `success` (boolean): Indicates if the operation was successful
- `message` (string): Descriptive message about the operation result
- `error` (string, optional): Error type when success is false
- Additional fields specific to each tool's purpose

## Implementation Notes

- All database operations must use SQLModel ORM
- All user validation must check JWT token authenticity
- All responses must be properly typed with Pydantic models
- Error handling must be consistent across all tools
- MCP server must be designed for extensibility to add new tools in the future