"""
Base model definitions for the Todo AI Chatbot Integration
"""
from sqlmodel import SQLModel
from datetime import datetime


class BaseChatModel(SQLModel):
    """Base model for all chat-related models"""

    def update_timestamp(self):
        """Update the updated_at timestamp"""
        if hasattr(self, 'updated_at'):
            self.updated_at = datetime.utcnow()