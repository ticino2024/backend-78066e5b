"""User endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.db.models.user import User
from app.schemas.user import UserResponse, UserUpdate
from app.core.security import get_current_user

router = APIRouter()


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Get current user",
    description="Get the currently authenticated user's information",
    responses={
        200: {"description": "User retrieved successfully"},
        401: {"description": "Not authenticated"}
    }
)
async def get_current_user_info(
    current_user: User = Depends(get_current_user)
) -> UserResponse:
    """Get current user information."""
    return UserResponse.model_validate(current_user)


@router.put(
    "/me",
    response_model=UserResponse,
    summary="Update current user",
    description="Update the currently authenticated user's information",
    responses={
        200: {"description": "User updated successfully"},
        401: {"description": "Not authenticated"},
        409: {"description": "Email already in use"}
    }
)
async def update_current_user(
    user_data: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> UserResponse:
    """Update current user information."""
    
    # Check if email is being updated and if it's already in use
    if user_data.email and user_data.email != current_user.email:
        from sqlalchemy import select
        result = await db.execute(select(User).where(User.email == user_data.email))
        existing_user = result.scalar_one_or_none()
        
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already in use"
            )
        
        current_user.email = user_data.email
    
    if user_data.name:
        current_user.name = user_data.name
    
    await db.commit()
    await db.refresh(current_user)
    
    return UserResponse.model_validate(current_user)
