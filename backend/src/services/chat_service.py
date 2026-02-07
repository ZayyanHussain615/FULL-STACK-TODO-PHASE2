"""
Core chat service for handling conversation logic
"""
from typing import List, Optional, Dict, Any
from datetime import datetime
from sqlmodel import Session, select
from uuid import UUID
import json
from ..models.todo_chat_models import (
    Conversation, Message, ChatTaskAction,
    SenderType, ActionType, StatusType
)


class ChatService:
    """Service class for handling chat operations"""

    def __init__(self, session: Session):
        self.session = session

    def create_conversation(self, user_id: int, title: Optional[str] = None) -> Conversation:
        """Create a new conversation for a user"""
        conversation = Conversation(
            user_id=user_id,
            title=title
        )
        self.session.add(conversation)
        self.session.commit()
        self.session.refresh(conversation)
        return conversation

    def get_conversation(self, conversation_id: UUID) -> Optional[Conversation]:
        """Retrieve a specific conversation"""
        statement = select(Conversation).where(Conversation.id == conversation_id)
        return self.session.exec(statement).first()

    def get_user_conversations(self, user_id: int) -> List[Conversation]:
        """Get all conversations for a specific user"""
        statement = select(Conversation).where(Conversation.user_id == user_id)
        return self.session.exec(statement).all()

    def add_message_to_conversation(
        self,
        conversation_id: UUID,
        sender_type: SenderType,
        content: str,
        role: str,
        metadata: Optional[Dict[str, Any]] = None
    ) -> Message:
        """Add a message to a conversation"""
        message = Message(
            conversation_id=conversation_id,
            sender_type=sender_type,
            content=content,
            role=role,
            metadata_json=metadata
        )
        self.session.add(message)
        self.session.commit()
        self.session.refresh(message)

        # Update conversation timestamp
        conversation = self.get_conversation(conversation_id)
        conversation.updated_at = datetime.utcnow()
        self.session.add(conversation)
        self.session.commit()

        return message

    def get_messages_for_conversation(
        self,
        conversation_id: UUID,
        limit: int = 50,
        offset: int = 0
    ) -> List[Message]:
        """Get messages for a specific conversation"""
        statement = (
            select(Message)
            .where(Message.conversation_id == conversation_id)
            .order_by(Message.timestamp.asc())
            .offset(offset)
            .limit(limit)
        )
        return self.session.exec(statement).all()

    def create_task_action(
        self,
        message_id: UUID,
        action_type: ActionType,
        task_details: Optional[Dict[str, Any]] = None,
        result_message: Optional[str] = None
    ) -> ChatTaskAction:
        """Create a record of an AI action on a task"""
        task_action = ChatTaskAction(
            message_id=message_id,
            action_type=action_type,
            task_details=task_details,
            result_message=result_message
        )
        self.session.add(task_action)
        self.session.commit()
        self.session.refresh(task_action)
        return task_action

    def update_task_action_status(
        self,
        action_id: UUID,
        status: StatusType,
        result_message: Optional[str] = None
    ) -> ChatTaskAction:
        """Update the status of a task action"""
        task_action = self.session.get(ChatTaskAction, action_id)
        if not task_action:
            raise ValueError(f"Task action {action_id} not found")

        task_action.status = status
        if result_message:
            task_action.result_message = result_message

        self.session.add(task_action)
        self.session.commit()
        self.session.refresh(task_action)
        return task_action

    def get_recent_messages(
        self,
        conversation_id: UUID,
        limit: int = 10
    ) -> List[Message]:
        """Get recent messages for context"""
        statement = (
            select(Message)
            .where(Message.conversation_id == conversation_id)
            .order_by(Message.timestamp.desc())
            .limit(limit)
        )
        messages = self.session.exec(statement).all()
        # Reverse to get chronological order
        return list(reversed(messages))

    def validate_user_conversation_access(
        self,
        conversation_id: UUID,
        user_id: int
    ) -> bool:
        """Validate that a user has access to a specific conversation"""
        conversation = self.get_conversation(conversation_id)
        if not conversation:
            return False
        return conversation.user_id == user_id

    def validate_user_message_access(
        self,
        message_id: UUID,
        user_id: int
    ) -> bool:
        """Validate that a user has access to a specific message"""
        message = self.session.get(Message, message_id)
        if not message:
            return False

        conversation = self.get_conversation(message.conversation_id)
        if not conversation:
            return False

        return conversation.user_id == user_id