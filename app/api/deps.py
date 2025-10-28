"""API dependencies."""

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.db.models.user import User
from app.core.security import get_current_user

# Reusable dependencies
CurrentUser = Depends(get_current_user)
DatabaseSession = Depends(get_db)
