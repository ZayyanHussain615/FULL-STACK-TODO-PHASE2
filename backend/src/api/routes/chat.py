"""
Chat API routes for the Todo AI Chatbot Integration
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import List, Optional
from datetime import datetime
import uuid
import os
from pydantic import BaseModel

from ...services.chat_service import ChatService
from ...models.todo_chat_models import (
    Conversation, Message, ChatTaskAction,
    SenderType, ActionType, StatusType
)
from ...services.authentication import verify_user_owns_conversation
from ..deps import DatabaseSession, CurrentUser
from ...integrations.openai_client import OpenAIClient  # We'll create this


router = APIRouter(prefix="/chat", tags=["chat"])


class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None


class ChatResponse(BaseModel):
    conversation_id: str
    message: str
    timestamp: datetime
    action_taken: Optional[dict] = None


class ConversationResponse(BaseModel):
    id: uuid.UUID
    title: Optional[str]
    created_at: datetime
    updated_at: datetime
    is_active: bool


class MessageResponse(BaseModel):
    id: uuid.UUID
    conversation_id: uuid.UUID
    sender_type: str
    content: str
    timestamp: datetime
    role: str
    metadata: Optional[dict] = None


@router.post("/", response_model=ChatResponse)
async def send_message(
    request: ChatRequest,
    current_user_id: int = CurrentUser,
    session: Session = DatabaseSession
):
    """
    Send a message to the AI assistant and receive a response
    """
    chat_service = ChatService(session)

    # Create or get conversation
    if request.conversation_id:
        conversation_id = uuid.UUID(request.conversation_id)
        # Verify user owns this conversation
        if not chat_service.validate_user_conversation_access(conversation_id, current_user_id):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied: You don't own this conversation"
            )
    else:
        # Create new conversation
        conversation = chat_service.create_conversation(
            user_id=current_user_id,
            title=f"Chat: {request.message[:50]}" if len(request.message) > 50 else request.message
        )
        conversation_id = conversation.id

    # Add user message to conversation
    user_message = chat_service.add_message_to_conversation(
        conversation_id=conversation_id,
        sender_type=SenderType.user,
        content=request.message,
        role="user"
    )

    # Get AI response
    try:
        # Initialize OpenAI client
        openai_client = OpenAIClient(api_key=os.getenv("OPENAI_API_KEY"))

        # Get conversation history for context
        recent_messages = chat_service.get_recent_messages(conversation_id, limit=10)
        conversation_history = [
            {"role": msg.role, "content": msg.content}
            for msg in recent_messages
        ]

        # Get AI response
        ai_response = await openai_client.get_chat_response(
            user_message=request.message,
            conversation_history=conversation_history
        )

        # Add AI response to conversation
        ai_message = chat_service.add_message_to_conversation(
            conversation_id=conversation_id,
            sender_type=SenderType.ai,
            content=ai_response.text,
            role="assistant",
            metadata=ai_response.metadata
        )

        # If AI suggested performing a task action, create it
        action_taken = None
        if ai_response.action:
            task_action = chat_service.create_task_action(
                message_id=ai_message.id,
                action_type=ai_response.action.type,
                task_details=ai_response.action.details,
                result_message=ai_response.action.result_message
            )
            action_taken = {
                "type": task_action.action_type.value,
                "status": task_action.status.value,
                "result_message": task_action.result_message
            }

        return ChatResponse(
            conversation_id=str(conversation_id),
            message=ai_response.text,
            timestamp=datetime.utcnow(),
            action_taken=action_taken
        )

    except Exception as e:
        # Add error response to conversation
        error_message = chat_service.add_message_to_conversation(
            conversation_id=conversation_id,
            sender_type=SenderType.ai,
            content="Sorry, I encountered an error processing your request.",
            role="assistant"
        )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing chat request: {str(e)}"
        )


@router.get("/conversations", response_model=List[ConversationResponse])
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
            title=conv.title,
            created_at=conv.created_at,
            updated_at=conv.updated_at,
            is_active=conv.is_active
        )
        for conv in conversations
    ]


@router.post("/conversations", response_model=ConversationResponse)
async def create_new_conversation(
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
        created_at=new_conversation.created_at,
        updated_at=new_conversation.updated_at,
        is_active=new_conversation.is_active
    )


@router.get("/conversations/{conversation_id}", response_model=List[MessageResponse])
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
            timestamp=msg.timestamp,
            role=msg.role,
            metadata=msg.metadata_json
        )
        for msg in messages
    ]


@router.delete("/conversations/{conversation_id}")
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