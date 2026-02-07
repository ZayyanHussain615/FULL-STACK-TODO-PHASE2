"""
MCP (Model Context Protocol) Tool Server for the Todo AI Chatbot Integration
Provides standardized tools for AI agents to interact with todo functionality
"""
import asyncio
import json
from typing import Dict, Any, List
from enum import Enum
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
from sqlmodel import Session
import uuid

from ..models.todo_chat_models import ActionType
from ..services.chat_service import ChatService
from ..database import get_session  # Assuming this exists in the original project


class ToolParameter(BaseModel):
    """Definition of a tool parameter"""
    name: str
    type: str
    description: str
    required: bool = True


class ToolDefinition(BaseModel):
    """Definition of an MCP tool"""
    name: str
    description: str
    parameters: List[ToolParameter]


class MCPToolServer:
    """
    MCP Tool Server that provides standardized tools for AI agents
    This ensures AI agents interact safely with data through standardized tools
    rather than direct database access
    """

    def __init__(self):
        self.tools: Dict[str, callable] = {}
        self.tool_definitions: Dict[str, ToolDefinition] = {}
        self.app = FastAPI(title="MCP Tool Server for Todo Chatbot", version="1.0.0")

        # Register all available tools
        self._register_tools()

    def _register_tools(self):
        """Register all available MCP tools"""
        # Task management tools
        self._register_tool(
            "create_task",
            "Create a new task for the user",
            [
                ToolParameter(name="title", type="string", description="Title of the task"),
                ToolParameter(name="description", type="string", description="Detailed description of the task", required=False),
                ToolParameter(name="due_date", type="string", description="Due date for the task (ISO format)", required=False),
            ],
            self._execute_create_task
        )

        self._register_tool(
            "update_task",
            "Update an existing task for the user",
            [
                ToolParameter(name="task_id", type="string", description="ID of the task to update"),
                ToolParameter(name="title", type="string", description="New title of the task", required=False),
                ToolParameter(name="description", type="string", description="New description of the task", required=False),
                ToolParameter(name="completed", type="boolean", description="Whether the task is completed", required=False),
                ToolParameter(name="due_date", type="string", description="New due date for the task", required=False),
            ],
            self._execute_update_task
        )

        self._register_tool(
            "delete_task",
            "Delete an existing task for the user",
            [
                ToolParameter(name="task_id", type="string", description="ID of the task to delete"),
            ],
            self._execute_delete_task
        )

        self._register_tool(
            "query_tasks",
            "Query tasks for the user with various filters",
            [
                ToolParameter(name="status", type="string", description="Filter by status (all, completed, pending)", required=False),
                ToolParameter(name="limit", type="integer", description="Maximum number of tasks to return", required=False),
                ToolParameter(name="search_term", type="string", description="Search term to filter tasks", required=False),
            ],
            self._execute_query_tasks
        )

        self._register_tool(
            "get_task_details",
            "Get detailed information about a specific task",
            [
                ToolParameter(name="task_id", type="string", description="ID of the task to get details for"),
            ],
            self._execute_get_task_details
        )

    def _register_tool(
        self,
        name: str,
        description: str,
        parameters: List[ToolParameter],
        executor: callable
    ):
        """Register a new tool with the server"""
        self.tools[name] = executor
        self.tool_definitions[name] = ToolDefinition(
            name=name,
            description=description,
            parameters=parameters
        )

    def _validate_parameters(self, tool_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Validate that required parameters are provided"""
        if tool_name not in self.tool_definitions:
            raise ValueError(f"Unknown tool: {tool_name}")

        tool_def = self.tool_definitions[tool_name]
        validated_params = {}

        for param_def in tool_def.parameters:
            if param_def.required and param_def.name not in params:
                raise ValueError(f"Missing required parameter: {param_def.name}")

            if param_def.name in params:
                validated_params[param_def.name] = params[param_def.name]

        return validated_params

    def _execute_create_task(self, db_session: Session, user_id: int, params: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the create_task tool"""
        # Note: This is a simplified implementation
        # In reality, you would call your existing todo service

        # For now, we'll simulate creating a task
        # This would normally interface with your existing task system
        task_data = {
            "id": str(uuid.uuid4()),
            "title": params.get("title", ""),
            "description": params.get("description", ""),
            "due_date": params.get("due_date"),
            "completed": False,
            "created_at": "2023-12-01T10:00:00Z"
        }

        # In a real implementation, you'd call your existing todo service here
        # For now, returning the simulated task data
        return {
            "status": "success",
            "message": f"Task '{params['title']}' created successfully",
            "task": task_data
        }

    def _execute_update_task(self, db_session: Session, user_id: int, params: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the update_task tool"""
        task_id = params.get("task_id")

        # Simulate updating a task
        # In a real implementation, you'd call your existing todo service
        return {
            "status": "success",
            "message": f"Task '{task_id}' updated successfully",
            "task_id": task_id
        }

    def _execute_delete_task(self, db_session: Session, user_id: int, params: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the delete_task tool"""
        task_id = params.get("task_id")

        # Simulate deleting a task
        # In a real implementation, you'd call your existing todo service
        return {
            "status": "success",
            "message": f"Task '{task_id}' deleted successfully",
            "task_id": task_id
        }

    def _execute_query_tasks(self, db_session: Session, user_id: int, params: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the query_tasks tool"""
        # Simulate querying tasks
        # In a real implementation, you'd call your existing todo service
        status_filter = params.get("status", "all")
        limit = params.get("limit", 10)
        search_term = params.get("search_term", "")

        # Return sample tasks (in real app, this would come from database)
        sample_tasks = [
            {"id": str(uuid.uuid4()), "title": "Sample task 1", "completed": False},
            {"id": str(uuid.uuid4()), "title": "Sample task 2", "completed": True},
        ]

        return {
            "status": "success",
            "tasks": sample_tasks[:limit],
            "count": len(sample_tasks[:limit])
        }

    def _execute_get_task_details(self, db_session: Session, user_id: int, params: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the get_task_details tool"""
        task_id = params.get("task_id")

        # Simulate getting task details
        # In a real implementation, you'd call your existing todo service
        return {
            "status": "success",
            "task": {
                "id": task_id,
                "title": f"Details for task {task_id}",
                "description": "This is a sample task description",
                "completed": False,
                "created_at": "2023-12-01T10:00:00Z",
                "updated_at": "2023-12-01T10:00:00Z"
            }
        }

    async def execute_tool(self, tool_name: str, user_id: int, params: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a tool with the given parameters"""
        try:
            # Validate parameters
            validated_params = self._validate_parameters(tool_name, params)

            # Get database session
            # Using context manager approach to get session
            with get_session() as session:
                # Execute the tool
                if tool_name in self.tools:
                    result = self.tools[tool_name](session, user_id, validated_params)
                    return result
                else:
                    raise ValueError(f"Unknown tool: {tool_name}")

        except Exception as e:
            return {
                "status": "error",
                "message": str(e)
            }

    def get_available_tools(self) -> List[ToolDefinition]:
        """Return all available tools"""
        return list(self.tool_definitions.values())


# Global instance of the tool server
mcp_tool_server = MCPToolServer()