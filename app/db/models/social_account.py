"""Social account model."""

from sqlalchemy import Column, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.db.base import BaseModel


class SocialAccount(BaseModel):
    """Social media account model."""
    
    __tablename__ = "social_accounts"
    
    user_id = Column(String, ForeignKey("users.id"), nullable=False, index=True)
    platform = Column(String(50), nullable=False)  # twitter, instagram, facebook, linkedin, etc.
    account_name = Column(String(100), nullable=False)
    account_url = Column(String(500))
    access_token = Column(Text)  # Encrypted token for API access
    refresh_token = Column(Text)  # Encrypted refresh token
    
    # Relationships
    user = relationship("User", back_populates="social_accounts")
    posts = relationship("Post", back_populates="social_account", cascade="all, delete-orphan")
