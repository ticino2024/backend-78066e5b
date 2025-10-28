"""Post schemas."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class PostBase(BaseModel):
    """Base post schema."""
    
    social_account_id: str = Field(..., description="Social account ID")
    content: str = Field(..., min_length=1, description="Post content")
    post_type: str = Field(..., max_length=50, description="Post type (text, image, video, link)")
    post_url: Optional[str] = Field(None, max_length=500, description="Post URL")
    published_at: datetime = Field(..., description="Publication timestamp")


class PostCreate(PostBase):
    """Post creation schema."""
    
    platform_post_id: Optional[str] = Field(None, max_length=255, description="Platform post ID")


class PostUpdate(BaseModel):
    """Post update schema."""
    
    content: Optional[str] = Field(None, min_length=1, description="Post content")
    post_type: Optional[str] = Field(None, max_length=50, description="Post type")
    post_url: Optional[str] = Field(None, max_length=500, description="Post URL")


class PostResponse(BaseModel):
    """Post response schema."""
    
    id: str = Field(..., description="Post ID")
    user_id: str = Field(..., description="User ID")
    social_account_id: str = Field(..., description="Social account ID")
    platform_post_id: Optional[str] = Field(None, description="Platform post ID")
    content: str = Field(..., description="Post content")
    post_type: str = Field(..., description="Post type")
    post_url: Optional[str] = Field(None, description="Post URL")
    published_at: datetime = Field(..., description="Publication timestamp")
    likes_count: int = Field(default=0, description="Number of likes")
    comments_count: int = Field(default=0, description="Number of comments")
    shares_count: int = Field(default=0, description="Number of shares")
    views_count: int = Field(default=0, description="Number of views")
    is_active: bool = Field(..., description="Post active status")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: Optional[datetime] = Field(None, description="Last update timestamp")
    
    class Config:
        from_attributes = True


class PostListResponse(BaseModel):
    """Post list response schema."""
    
    data: list[PostResponse] = Field(..., description="List of posts")
    total: int = Field(..., description="Total number of posts")
    page: int = Field(..., description="Current page")
    size: int = Field(..., description="Page size")
    pages: int = Field(..., description="Total number of pages")
