"""Engagement metric model."""

from sqlalchemy import Column, String, ForeignKey, Integer, DateTime
from sqlalchemy.orm import relationship
from app.db.base import BaseModel


class EngagementMetric(BaseModel):
    """Engagement metrics for posts over time."""
    
    __tablename__ = "engagement_metrics"
    
    post_id = Column(String, ForeignKey("posts.id"), nullable=False, index=True)
    recorded_at = Column(DateTime(timezone=True), nullable=False, index=True)
    
    # Engagement metrics
    likes = Column(Integer, default=0)
    comments = Column(Integer, default=0)
    shares = Column(Integer, default=0)
    views = Column(Integer, default=0)
    clicks = Column(Integer, default=0)
    saves = Column(Integer, default=0)
    
    # Calculated metrics
    engagement_rate = Column(Integer, default=0)  # Stored as percentage * 100
    reach = Column(Integer, default=0)
    impressions = Column(Integer, default=0)
    
    # Relationships
    post = relationship("Post", back_populates="engagement_metrics")
