"""
Conversation API routes for the Todo AI Chatbot Integration
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import List
import uuid
from pydantic import BaseModel

from ...services.chat_service import ChatService
from ...models.todo_chat_models import Conversation, Message
from ...services.authentication import verify_user_owns_conversation
from ..deps import DatabaseSession, CurrentUser


router = APIRouter(prefix="/conversations", tags=["conversations"])


class ConversationResponse(BaseModel):
    id: uuid.UUID
    title: str
    created_at: str
    updated_at: str
    is_active: bool


class MessageResponse(BaseModel):
    id: uuid.UUID
    conversation_id: uuid.UUID
    sender_type: str
    content: str
    timestamp: str
    role: str


@router.get("/", response_model=List[ConversationResponse])
async def get_user_conversations(
    current_user_id: int = CurrentUser,
    session: Session = DatabaseSession
):
    """
    Get all conversations for the authenticated user
    """
    chat_service = ChatService(session)
    conversations = chat_service.get_user_conversations(current_user_id)

    return [
        ConversationResponse(
            id=conv.id,
            title=conv.title or f"Chat #{conv.id}",
            created_at=conv.created_at.isoformat(),
            updated_at=conv.updated_at.isoformat(),
            is_active=conv.is_active
        )
        for conv in conversations
    ]


@router.get("/{conversation_id}", response_model=List[MessageResponse])
async def get_conversation_messages(
    conversation_id: str,
    current_user_id: int = CurrentUser,
    session: Session = DatabaseSession,
    limit: int = 50,
    offset: int = 0
):
    """
    Get messages for a specific conversation
    """
    chat_service = ChatService(session)
    conv_uuid = uuid.UUID(conversation_id)

    # Verify user owns this conversation
    if not chat_service.validate_user_conversation_access(conv_uuid, current_user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: You don't own this conversation"
        )

    messages = chat_service.get_messages_for_conversation(conv_uuid, limit, offset)

    return [
        MessageResponse(
            id=msg.id,
            conversation_id=msg.conversation_id,
            sender_type=msg.sender_type.value,
            content=msg.content,
            timestamp=msg.timestamp.isoformat(),
            role=msg.role
        )
        for msg in messages
    ]


@router.post("/", response_model=ConversationResponse)
async def create_conversation(
    current_user_id: int = CurrentUser,
    session: Session = DatabaseSession
):
    """
    Create a new conversation
    """
    chat_service = ChatService(session)
    new_conversation = chat_service.create_conversation(
        user_id=current_user_id,
        title="New Chat"
    )

    return ConversationResponse(
        id=new_conversation.id,
        title=new_conversation.title,
        created_at=new_conversation.created_at.isoformat(),
        updated_at=new_conversation.updated_at.isoformat(),
        is_active=new_conversation.is_active
    )


@router.delete("/{conversation_id}")
async def delete_conversation(
    conversation_id: str,
    current_user_id: int = CurrentUser,
    session: Session = DatabaseSession
):
    """
    Delete a conversation and its messages
    """
    chat_service = ChatService(session)
    conv_uuid = uuid.UUID(conversation_id)

    # Verify user owns this conversation
    if not chat_service.validate_user_conversation_access(conv_uuid, current_user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: You don't own this conversation"
        )

    # In a real implementation, we might want to soft-delete
    # For now, let's just deactivate the conversation
    conversation = chat_service.get_conversation(conv_uuid)
    conversation.is_active = False
    session.add(conversation)
    session.commit()

    return {"success": True}