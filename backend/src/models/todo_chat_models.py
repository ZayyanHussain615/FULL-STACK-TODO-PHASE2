"""
Database models for the Todo AI Chatbot Integration
Following SQLModel for consistency with existing application
"""
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime
from enum import Enum
import uuid


class SenderType(str, Enum):
    user = "user"
    ai = "ai"


class ActionType(str, Enum):
    create = "create"
    update = "update"
    delete = "delete"
    query = "query"


class StatusType(str, Enum):
    pending = "pending"
    completed = "completed"
    failed = "failed"


# Association table for conversation participants (if needed for group chats in future)
class Conversation(SQLModel, table=True):
    __tablename__ = "conversations"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: int = Field(foreign_key="users.id", nullable=False)  # References existing User model
    title: Optional[str] = Field(default=None, max_length=255)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    is_active: bool = Field(default=True)

    # Relationships
    messages: List["Message"] = Relationship(back_populates="conversation")


class Message(SQLModel, table=True):
    __tablename__ = "messages"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    conversation_id: uuid.UUID = Field(foreign_key="conversations.id", nullable=False)
    sender_type: SenderType = Field(nullable=False)
    content: str = Field(nullable=False)  # The actual message content
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    role: str = Field(nullable=False)  # 'user' or 'assistant'
    metadata_json: Optional[dict] = Field(default=None, sa_column_kwargs={"name": "metadata"})  # JSON field for additional data

    # Relationships
    conversation: Conversation = Relationship(back_populates="messages")


class ChatTaskAction(SQLModel, table=True):
    __tablename__ = "chat_task_actions"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    message_id: uuid.UUID = Field(foreign_key="messages.id", nullable=False)
    action_type: ActionType = Field(nullable=False)
    task_details: Optional[dict] = Field(default=None)  # JSON field for task specifics
    status: StatusType = Field(default=StatusType.pending)
    result_message: Optional[str] = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    message: Message = Relationship(back_populates="task_actions")


# Add relationship to Message model
Message.model_rebuild()