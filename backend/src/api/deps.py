"""
Dependency injection for API endpoints
"""
from fastapi import Depends
from sqlmodel import Session
from ...database import get_session  # Assuming this exists in the original project
from .authentication import get_current_user_id


def get_db_session():
    """Get database session dependency"""
    yield from get_session()


# Common dependencies
CurrentUser = Depends(get_current_user_id)
DatabaseSession = Depends(get_db_session)