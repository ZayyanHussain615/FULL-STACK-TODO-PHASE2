"""
OpenAI client for AI chat functionality
"""
import openai
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
from enum import Enum
import os
from ..models.todo_chat_models import ActionType


class TaskAction(BaseModel):
    """Represents an action to be taken on a task"""
    type: ActionType
    details: Optional[Dict[str, Any]] = None
    result_message: Optional[str] = None


class AIResponse(BaseModel):
    """Response from the AI assistant"""
    text: str
    metadata: Optional[Dict[str, Any]] = None
    action: Optional[TaskAction] = None


class OpenAIClient:
    """Client for interacting with OpenAI API"""

    def __init__(self, api_key: str):
        if not api_key:
            raise ValueError("OpenAI API key is required")

        openai.api_key = api_key
        self.client = openai.OpenAI(api_key=api_key)

    async def get_chat_response(
        self,
        user_message: str,
        conversation_history: List[Dict[str, str]],
        model: str = "gpt-3.5-turbo"
    ) -> AIResponse:
        """
        Get a response from the AI assistant
        """
        try:
            # Prepare the messages for the API
            system_message = {
                "role": "system",
                "content": """You are a helpful AI assistant integrated with a todo application.
                You can help users manage their tasks by creating, updating, and querying tasks.
                When a user gives a command like 'Add task to buy groceries',
                'Mark task completed', or 'What tasks do I have?', interpret the intent
                and respond appropriately. Only suggest performing task actions if the user
                clearly wants to modify their tasks."""
            }

            # Combine system message with conversation history and user message
            messages = [system_message] + conversation_history + [{"role": "user", "content": user_message}]

            # Call OpenAI API
            response = self.client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=0.7,
                max_tokens=500
            )

            ai_text = response.choices[0].message.content.strip()

            # Analyze the user's message to determine if any task action is needed
            action = await self._analyze_intent_and_extract_task(user_message)

            # Prepare metadata about the interaction
            metadata = {
                "model": model,
                "timestamp": response.created,
                "tokens_used": response.usage.total_tokens if response.usage else None
            }

            return AIResponse(
                text=ai_text,
                metadata=metadata,
                action=action
            )

        except Exception as e:
            # Return an error response if there's an issue with the AI service
            return AIResponse(
                text="Sorry, I encountered an error processing your request. Please try again.",
                metadata={"error": str(e)},
                action=None
            )

    async def _analyze_intent_and_extract_task(self, user_message: str) -> Optional[TaskAction]:
        """
        Analyze the user message to determine if a task operation is needed
        This is a simplified implementation - in production, you'd want more sophisticated NLP
        """
        message_lower = user_message.lower().strip()

        # Check for task creation intent
        create_keywords = ["add", "create", "make", "new", "remind me", "need to", "have to", "want to"]
        if any(keyword in message_lower for keyword in create_keywords):
            # Try to extract task details
            import re

            # Simple pattern to extract task details (in a real app, use more sophisticated NLP)
            title_match = re.search(r"'([^']*)'|\"([^\"]*)\"|([^.!?]*)", user_message)
            title = None
            if title_match:
                groups = title_match.groups()
                title = next(filter(None, groups), None)

            # Check if it contains date/time info
            date_time_patterns = [r"today|tonight", r"tomorrow", r"\d{1,2}:\d{2}", r"in \d+ days?"]
            date_info = []
            for pattern in date_time_patterns:
                matches = re.findall(pattern, message_lower)
                date_info.extend(matches)

            task_details = {
                "title": title or user_message[:100],
                "description": f"Created via chat: {user_message}",
                "due_date": date_info[0] if date_info else None
            }

            return TaskAction(
                type=ActionType.create,
                details=task_details
            )

        # Check for task update intent
        update_keywords = ["complete", "done", "finished", "mark", "update", "change"]
        if any(keyword in message_lower for keyword in update_keywords):
            return TaskAction(
                type=ActionType.update,
                details={"status": "completed"}
            )

        # Check for task deletion intent
        delete_keywords = ["remove", "delete", "cancel", "get rid of"]
        if any(keyword in message_lower for keyword in delete_keywords):
            return TaskAction(
                type=ActionType.delete
            )

        # Check for task query intent
        query_keywords = ["what", "do i have", "list", "show", "tasks", "reminders", "schedule"]
        if any(keyword in message_lower for keyword in query_keywords):
            return TaskAction(
                type=ActionType.query
            )

        # No specific task action detected
        return None

    def get_embedding(self, text: str, model: str = "text-embedding-ada-002") -> List[float]:
        """
        Get embeddings for text (useful for similarity search, context matching)
        """
        try:
            response = self.client.embeddings.create(input=text, model=model)
            return response.data[0].embedding
        except Exception as e:
            raise e