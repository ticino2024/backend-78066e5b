"""Social account endpoints."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import get_db
from app.db.models.user import User
from app.db.models.social_account import SocialAccount
from app.schemas.social_account import (
    SocialAccountCreate,
    SocialAccountUpdate,
    SocialAccountResponse,
    SocialAccountListResponse
)
from app.core.security import get_current_user

router = APIRouter()


@router.post(
    "",
    response_model=SocialAccountResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create social account",
    description="Link a new social media account",
    responses={
        201: {"description": "Social account created successfully"},
        401: {"description": "Not authenticated"},
        400: {"description": "Invalid input data"}
    }
)
async def create_social_account(
    account_data: SocialAccountCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> SocialAccountResponse:
    """Create a new social account."""
    
    social_account = SocialAccount(
        user_id=current_user.id,
        platform=account_data.platform,
        account_name=account_data.account_name,
        account_url=account_data.account_url,
        access_token=account_data.access_token,
        refresh_token=account_data.refresh_token
    )
    
    db.add(social_account)
    await db.commit()
    await db.refresh(social_account)
    
    return SocialAccountResponse.model_validate(social_account)


@router.get(
    "",
    response_model=SocialAccountListResponse,
    summary="List social accounts",
    description="Get all social accounts for the current user",
    responses={
        200: {"description": "Social accounts retrieved successfully"},
        401: {"description": "Not authenticated"}
    }
)
async def list_social_accounts(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> SocialAccountListResponse:
    """List all social accounts for the current user."""
    
    result = await db.execute(
        select(SocialAccount)
        .where(SocialAccount.user_id == current_user.id, SocialAccount.is_active == True)
        .order_by(SocialAccount.created_at.desc())
    )
    accounts = result.scalars().all()
    
    return SocialAccountListResponse(
        data=[SocialAccountResponse.model_validate(account) for account in accounts],
        total=len(accounts)
    )


@router.get(
    "/{account_id}",
    response_model=SocialAccountResponse,
    summary="Get social account",
    description="Get a specific social account by ID",
    responses={
        200: {"description": "Social account retrieved successfully"},
        401: {"description": "Not authenticated"},
        404: {"description": "Social account not found"}
    }
)
async def get_social_account(
    account_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> SocialAccountResponse:
    """Get a specific social account."""
    
    result = await db.execute(
        select(SocialAccount)
        .where(
            SocialAccount.id == account_id,
            SocialAccount.user_id == current_user.id,
            SocialAccount.is_active == True
        )
    )
    account = result.scalar_one_or_none()
    
    if not account:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Social account not found"
        )
    
    return SocialAccountResponse.model_validate(account)


@router.put(
    "/{account_id}",
    response_model=SocialAccountResponse,
    summary="Update social account",
    description="Update a social account's information",
    responses={
        200: {"description": "Social account updated successfully"},
        401: {"description": "Not authenticated"},
        404: {"description": "Social account not found"}
    }
)
async def update_social_account(
    account_id: str,
    account_data: SocialAccountUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> SocialAccountResponse:
    """Update a social account."""
    
    result = await db.execute(
        select(SocialAccount)
        .where(
            SocialAccount.id == account_id,
            SocialAccount.user_id == current_user.id,
            SocialAccount.is_active == True
        )
    )
    account = result.scalar_one_or_none()
    
    if not account:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Social account not found"
        )
    
    # Update fields if provided
    if account_data.account_name:
        account.account_name = account_data.account_name
    if account_data.account_url:
        account.account_url = account_data.account_url
    if account_data.access_token:
        account.access_token = account_data.access_token
    if account_data.refresh_token:
        account.refresh_token = account_data.refresh_token
    
    await db.commit()
    await db.refresh(account)
    
    return SocialAccountResponse.model_validate(account)


@router.delete(
    "/{account_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete social account",
    description="Delete (soft delete) a social account",
    responses={
        204: {"description": "Social account deleted successfully"},
        401: {"description": "Not authenticated"},
        404: {"description": "Social account not found"}
    }
)
async def delete_social_account(
    account_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete a social account (soft delete)."""
    
    result = await db.execute(
        select(SocialAccount)
        .where(
            SocialAccount.id == account_id,
            SocialAccount.user_id == current_user.id,
            SocialAccount.is_active == True
        )
    )
    account = result.scalar_one_or_none()
    
    if not account:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Social account not found"
        )
    
    account.is_active = False
    await db.commit()
    
    return None
