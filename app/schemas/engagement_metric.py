"""Engagement metric schemas."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class EngagementMetricBase(BaseModel):
    """Base engagement metric schema."""
    
    likes: int = Field(default=0, ge=0, description="Number of likes")
    comments: int = Field(default=0, ge=0, description="Number of comments")
    shares: int = Field(default=0, ge=0, description="Number of shares")
    views: int = Field(default=0, ge=0, description="Number of views")
    clicks: int = Field(default=0, ge=0, description="Number of clicks")
    saves: int = Field(default=0, ge=0, description="Number of saves")
    reach: int = Field(default=0, ge=0, description="Reach")
    impressions: int = Field(default=0, ge=0, description="Impressions")


class EngagementMetricCreate(EngagementMetricBase):
    """Engagement metric creation schema."""
    
    post_id: str = Field(..., description="Post ID")
    recorded_at: datetime = Field(default_factory=datetime.utcnow, description="Recording timestamp")


class EngagementMetricResponse(BaseModel):
    """Engagement metric response schema."""
    
    id: str = Field(..., description="Metric ID")
    post_id: str = Field(..., description="Post ID")
    recorded_at: datetime = Field(..., description="Recording timestamp")
    likes: int = Field(..., description="Number of likes")
    comments: int = Field(..., description="Number of comments")
    shares: int = Field(..., description="Number of shares")
    views: int = Field(..., description="Number of views")
    clicks: int = Field(..., description="Number of clicks")
    saves: int = Field(..., description="Number of saves")
    engagement_rate: int = Field(..., description="Engagement rate (percentage * 100)")
    reach: int = Field(..., description="Reach")
    impressions: int = Field(..., description="Impressions")
    created_at: datetime = Field(..., description="Creation timestamp")
    
    class Config:
        from_attributes = True


class EngagementMetricListResponse(BaseModel):
    """Engagement metric list response schema."""
    
    data: list[EngagementMetricResponse] = Field(..., description="List of engagement metrics")
    total: int = Field(..., description="Total number of metrics")
