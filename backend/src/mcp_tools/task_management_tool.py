"""
MCP Tool for managing tasks in the Todo AI Chatbot Integration
"""
from typing import Dict, Any
from sqlmodel import Session
import uuid
from datetime import datetime
from pydantic import BaseModel


class TaskDetails(BaseModel):
    """Structure for task details"""
    title: str
    description: str = ""
    completed: bool = False
    due_date: str = None
    created_at: str = None
    updated_at: str = None


class TaskManagementTool:
    """
    MCP Tool for managing tasks via the AI agent
    This tool provides safe access to task operations for the AI agent
    """

    def __init__(self):
        self.name = "task_management"
        self.description = "Tool for managing user tasks (create, update, delete, query)"

    async def execute(self, db_session: Session, user_id: int, action_type: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute a task management action

        Args:
            db_session: Database session
            user_id: ID of the user requesting the action
            action_type: Type of action (create, update, delete, query)
            params: Parameters for the action

        Returns:
            Dictionary with result of the action
        """
        try:
            if action_type == "create":
                return await self._create_task(db_session, user_id, params)
            elif action_type == "update":
                return await self._update_task(db_session, user_id, params)
            elif action_type == "delete":
                return await self._delete_task(db_session, user_id, params)
            elif action_type == "query":
                return await self._query_tasks(db_session, user_id, params)
            else:
                return {
                    "status": "error",
                    "message": f"Unknown action type: {action_type}"
                }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error executing task action: {str(e)}"
            }

    async def _create_task(self, db_session: Session, user_id: int, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create a new task
        """
        # Extract parameters
        title = params.get("title", "").strip()
        if not title:
            return {
                "status": "error",
                "message": "Task title is required"
            }

        description = params.get("description", "")
        completed = params.get("completed", False)
        due_date = params.get("due_date")

        # Create task data (in a real implementation, this would create an actual task record)
        # For now, simulating the creation
        new_task = {
            "id": str(uuid.uuid4()),
            "title": title,
            "description": description,
            "completed": completed,
            "due_date": due_date,
            "user_id": user_id,
            "created_at": datetime.utcnow().isoformat()
        }

        # In a real implementation, you would save to the database here
        # For now, we'll just return the new task data
        return {
            "status": "success",
            "message": f"Task '{title}' created successfully",
            "task": new_task
        }

    async def _update_task(self, db_session: Session, user_id: int, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Update an existing task
        """
        task_id = params.get("task_id")
        if not task_id:
            return {
                "status": "error",
                "message": "Task ID is required for update"
            }

        # Get the updates
        updates = {}
        if "title" in params:
            updates["title"] = params["title"]
        if "description" in params:
            updates["description"] = params["description"]
        if "completed" in params:
            updates["completed"] = params["completed"]
        if "due_date" in params:
            updates["due_date"] = params["due_date"]

        # In a real implementation, you would update the task in the database
        # For now, simulating the update
        updated_task = {
            "id": task_id,
            "title": params.get("title"),
            "description": params.get("description"),
            "completed": params.get("completed", False),
            "due_date": params.get("due_date"),
            "user_id": user_id,
            "updated_at": datetime.utcnow().isoformat()
        }

        return {
            "status": "success",
            "message": f"Task '{task_id}' updated successfully",
            "task": updated_task
        }

    async def _delete_task(self, db_session: Session, user_id: int, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Delete a task
        """
        task_id = params.get("task_id")
        if not task_id:
            return {
                "status": "error",
                "message": "Task ID is required for deletion"
            }

        # In a real implementation, you would delete the task from the database
        # For now, simulating the deletion
        return {
            "status": "success",
            "message": f"Task '{task_id}' deleted successfully",
            "task_id": task_id
        }

    async def _query_tasks(self, db_session: Session, user_id: int, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Query tasks based on filters
        """
        # Extract filters
        status_filter = params.get("status", "all")  # "all", "completed", "pending"
        limit = params.get("limit", 10)
        search_term = params.get("search_term", "").lower()

        # In a real implementation, you would query the database
        # For now, returning sample tasks
        sample_tasks = [
            {
                "id": str(uuid.uuid4()),
                "title": "Complete project proposal",
                "description": "Finish and submit the project proposal to the team",
                "completed": False,
                "due_date": "2023-12-15",
                "user_id": user_id
            },
            {
                "id": str(uuid.uuid4()),
                "title": "Buy groceries",
                "description": "Get milk, eggs, bread, and fruits",
                "completed": True,
                "due_date": "2023-12-05",
                "user_id": user_id
            },
            {
                "id": str(uuid.uuid4()),
                "title": "Schedule doctor appointment",
                "description": "Call the clinic to schedule annual checkup",
                "completed": False,
                "due_date": "2023-12-20",
                "user_id": user_id
            }
        ]

        # Apply filters
        filtered_tasks = []
        for task in sample_tasks:
            # Apply status filter
            if status_filter == "completed" and not task["completed"]:
                continue
            if status_filter == "pending" and task["completed"]:
                continue

            # Apply search term filter
            if search_term and search_term not in task["title"].lower() and search_term not in task["description"].lower():
                continue

            filtered_tasks.append(task)

        # Apply limit
        filtered_tasks = filtered_tasks[:limit]

        return {
            "status": "success",
            "tasks": filtered_tasks,
            "count": len(filtered_tasks)
        }


# Create global instance of the tool
task_management_tool = TaskManagementTool()