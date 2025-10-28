"""Social account schemas."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, HttpUrl


class SocialAccountBase(BaseModel):
    """Base social account schema."""
    
    platform: str = Field(..., max_length=50, description="Social media platform")
    account_name: str = Field(..., min_length=1, max_length=100, description="Account name")
    account_url: Optional[str] = Field(None, max_length=500, description="Account URL")


class SocialAccountCreate(SocialAccountBase):
    """Social account creation schema."""
    
    access_token: Optional[str] = Field(None, description="Access token for API access")
    refresh_token: Optional[str] = Field(None, description="Refresh token")


class SocialAccountUpdate(BaseModel):
    """Social account update schema."""
    
    account_name: Optional[str] = Field(None, min_length=1, max_length=100, description="Account name")
    account_url: Optional[str] = Field(None, max_length=500, description="Account URL")
    access_token: Optional[str] = Field(None, description="Access token for API access")
    refresh_token: Optional[str] = Field(None, description="Refresh token")


class SocialAccountResponse(BaseModel):
    """Social account response schema."""
    
    id: str = Field(..., description="Social account ID")
    user_id: str = Field(..., description="User ID")
    platform: str = Field(..., description="Social media platform")
    account_name: str = Field(..., description="Account name")
    account_url: Optional[str] = Field(None, description="Account URL")
    is_active: bool = Field(..., description="Account active status")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: Optional[datetime] = Field(None, description="Last update timestamp")
    
    class Config:
        from_attributes = True


class SocialAccountListResponse(BaseModel):
    """Social account list response schema."""
    
    data: list[SocialAccountResponse] = Field(..., description="List of social accounts")
    total: int = Field(..., description="Total number of accounts")
