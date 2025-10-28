"""Post model."""

from sqlalchemy import Column, String, ForeignKey, Text, DateTime, Integer
from sqlalchemy.orm import relationship
from app.db.base import BaseModel


class Post(BaseModel):
    """Social media post model."""
    
    __tablename__ = "posts"
    
    user_id = Column(String, ForeignKey("users.id"), nullable=False, index=True)
    social_account_id = Column(String, ForeignKey("social_accounts.id"), nullable=False, index=True)
    platform_post_id = Column(String(255))  # ID from the social media platform
    content = Column(Text, nullable=False)
    post_type = Column(String(50), nullable=False)  # text, image, video, link, etc.
    post_url = Column(String(500))
    published_at = Column(DateTime(timezone=True), nullable=False, index=True)
    
    # Basic metrics (cached for performance)
    likes_count = Column(Integer, default=0)
    comments_count = Column(Integer, default=0)
    shares_count = Column(Integer, default=0)
    views_count = Column(Integer, default=0)
    
    # Relationships
    user = relationship("User", back_populates="posts")
    social_account = relationship("SocialAccount", back_populates="posts")
    engagement_metrics = relationship("EngagementMetric", back_populates="post", cascade="all, delete-orphan")
