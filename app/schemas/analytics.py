"""Analytics schemas."""

from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class AnalyticsOverview(BaseModel):
    """Analytics overview schema."""
    
    total_posts: int = Field(..., description="Total number of posts")
    total_likes: int = Field(..., description="Total likes across all posts")
    total_comments: int = Field(..., description="Total comments across all posts")
    total_shares: int = Field(..., description="Total shares across all posts")
    total_views: int = Field(..., description="Total views across all posts")
    avg_engagement_rate: float = Field(..., description="Average engagement rate")
    total_reach: int = Field(..., description="Total reach")
    total_impressions: int = Field(..., description="Total impressions")
    period_start: datetime = Field(..., description="Period start date")
    period_end: datetime = Field(..., description="Period end date")


class PlatformPerformance(BaseModel):
    """Platform performance schema."""
    
    platform: str = Field(..., description="Social media platform")
    posts_count: int = Field(..., description="Number of posts")
    total_engagement: int = Field(..., description="Total engagement")
    avg_engagement_rate: float = Field(..., description="Average engagement rate")
    best_performing_post_id: Optional[str] = Field(None, description="Best performing post ID")


class EngagementTrend(BaseModel):
    """Engagement trend schema."""
    
    date: datetime = Field(..., description="Date")
    likes: int = Field(..., description="Total likes")
    comments: int = Field(..., description="Total comments")
    shares: int = Field(..., description="Total shares")
    views: int = Field(..., description="Total views")
    engagement_rate: float = Field(..., description="Engagement rate")


class ContentPerformance(BaseModel):
    """Content performance schema."""
    
    post_type: str = Field(..., description="Post type")
    posts_count: int = Field(..., description="Number of posts")
    avg_likes: float = Field(..., description="Average likes")
    avg_comments: float = Field(..., description="Average comments")
    avg_shares: float = Field(..., description="Average shares")
    avg_engagement_rate: float = Field(..., description="Average engagement rate")


class AnalyticsEngagementResponse(BaseModel):
    """Analytics engagement response schema."""
    
    overview: AnalyticsOverview = Field(..., description="Overview metrics")
    platform_performance: List[PlatformPerformance] = Field(..., description="Performance by platform")
    engagement_trends: List[EngagementTrend] = Field(..., description="Engagement trends over time")


class AnalyticsPerformanceResponse(BaseModel):
    """Analytics performance response schema."""
    
    content_performance: List[ContentPerformance] = Field(..., description="Performance by content type")
    top_posts: List = Field(..., description="Top performing posts")
    period_start: datetime = Field(..., description="Period start date")
    period_end: datetime = Field(..., description="Period end date")
