"""
MCP Tool for managing conversations in the Todo AI Chatbot Integration
"""
from typing import Dict, Any, List
from sqlmodel import Session
import uuid
from datetime import datetime
from pydantic import BaseModel


class ConversationTool:
    """
    MCP Tool for managing conversations via the AI agent
    This tool provides safe access to conversation operations for the AI agent
    """

    def __init__(self):
        self.name = "conversation_management"
        self.description = "Tool for managing conversations and messages (create, read, update, search)"

    async def execute(self, db_session: Session, user_id: int, action_type: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute a conversation management action

        Args:
            db_session: Database session
            user_id: ID of the user requesting the action
            action_type: Type of action (get_history, search_messages, etc.)
            params: Parameters for the action

        Returns:
            Dictionary with result of the action
        """
        try:
            if action_type == "get_history":
                return await self._get_conversation_history(db_session, user_id, params)
            elif action_type == "search_messages":
                return await self._search_messages(db_session, user_id, params)
            elif action_type == "get_recent_tasks":
                return await self._get_recent_tasks(db_session, user_id, params)
            else:
                return {
                    "status": "error",
                    "message": f"Unknown action type: {action_type}"
                }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error executing conversation action: {str(e)}"
            }

    async def _get_conversation_history(self, db_session: Session, user_id: int, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Get conversation history for context
        """
        limit = params.get("limit", 10)
        conversation_id = params.get("conversation_id")

        # This would normally query the actual database for conversation history
        # For now, returning sample data
        sample_messages = [
            {
                "role": "user",
                "content": "Add a task to buy groceries tomorrow",
                "timestamp": "2023-12-01T10:00:00Z"
            },
            {
                "role": "assistant",
                "content": "Sure, I've added 'buy groceries' to your tasks for tomorrow.",
                "timestamp": "2023-12-01T10:01:00Z"
            },
            {
                "role": "user",
                "content": "What tasks do I have for today?",
                "timestamp": "2023-12-01T10:02:00Z"
            }
        ]

        # Return the most recent messages based on limit
        recent_messages = sample_messages[-limit:] if len(sample_messages) >= limit else sample_messages

        return {
            "status": "success",
            "messages": recent_messages,
            "count": len(recent_messages)
        }

    async def _search_messages(self, db_session: Session, user_id: int, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Search messages in the conversation history
        """
        search_term = params.get("search_term", "").lower()
        limit = params.get("limit", 5)

        # This would normally query the actual database for relevant messages
        # For now, returning sample data
        all_messages = [
            {
                "id": str(uuid.uuid4()),
                "role": "user",
                "content": "Add a task to buy groceries tomorrow",
                "timestamp": "2023-12-01T10:00:00Z"
            },
            {
                "id": str(uuid.uuid4()),
                "role": "assistant",
                "content": "Sure, I've added 'buy groceries' to your tasks for tomorrow.",
                "timestamp": "2023-12-01T10:01:00Z"
            },
            {
                "id": str(uuid.uuid4()),
                "role": "user",
                "content": "Mark the meeting as completed",
                "timestamp": "2023-12-01T10:02:00Z"
            },
            {
                "id": str(uuid.uuid4()),
                "role": "assistant",
                "content": "I've marked your meeting task as completed.",
                "timestamp": "2023-12-01T10:03:00Z"
            }
        ]

        # Filter messages that contain the search term
        filtered_messages = []
        for msg in all_messages:
            if search_term in msg["content"].lower():
                filtered_messages.append(msg)

        # Limit the results
        limited_messages = filtered_messages[:limit]

        return {
            "status": "success",
            "messages": limited_messages,
            "count": len(limited_messages)
        }

    async def _get_recent_tasks(self, db_session: Session, user_id: int, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Get recently mentioned tasks from the conversation
        """
        limit = params.get("limit", 5)

        # This would normally query the actual database for tasks mentioned in recent conversations
        # For now, returning sample data
        sample_tasks = [
            {
                "id": str(uuid.uuid4()),
                "title": "Buy groceries",
                "status": "pending",
                "due_date": "tomorrow",
                "last_mentioned": "2023-12-01T10:00:00Z"
            },
            {
                "id": str(uuid.uuid4()),
                "title": "Schedule meeting",
                "status": "completed",
                "due_date": "today",
                "last_mentioned": "2023-12-01T09:30:00Z"
            }
        ]

        # Limit the results
        limited_tasks = sample_tasks[:limit]

        return {
            "status": "success",
            "tasks": limited_tasks,
            "count": len(limited_tasks)
        }


# Create global instance of the tool
conversation_tool = ConversationTool()