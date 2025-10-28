"""Post endpoints."""

from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
import math

from app.db.session import get_db
from app.db.models.user import User
from app.db.models.post import Post
from app.db.models.social_account import SocialAccount
from app.db.models.engagement_metric import EngagementMetric
from app.schemas.post import PostCreate, PostUpdate, PostResponse, PostListResponse
from app.schemas.engagement_metric import EngagementMetricCreate, EngagementMetricResponse, EngagementMetricListResponse
from app.core.security import get_current_user

router = APIRouter()


@router.post(
    "",
    response_model=PostResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create post",
    description="Create a new social media post",
    responses={
        201: {"description": "Post created successfully"},
        401: {"description": "Not authenticated"},
        404: {"description": "Social account not found"}
    }
)
async def create_post(
    post_data: PostCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> PostResponse:
    """Create a new post."""
    
    # Verify social account belongs to user
    result = await db.execute(
        select(SocialAccount)
        .where(
            SocialAccount.id == post_data.social_account_id,
            SocialAccount.user_id == current_user.id,
            SocialAccount.is_active == True
        )
    )
    social_account = result.scalar_one_or_none()
    
    if not social_account:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Social account not found"
        )
    
    post = Post(
        user_id=current_user.id,
        social_account_id=post_data.social_account_id,
        platform_post_id=post_data.platform_post_id,
        content=post_data.content,
        post_type=post_data.post_type,
        post_url=post_data.post_url,
        published_at=post_data.published_at
    )
    
    db.add(post)
    await db.commit()
    await db.refresh(post)
    
    return PostResponse.model_validate(post)


@router.get(
    "",
    response_model=PostListResponse,
    summary="List posts",
    description="Get all posts for the current user with pagination",
    responses={
        200: {"description": "Posts retrieved successfully"},
        401: {"description": "Not authenticated"}
    }
)
async def list_posts(
    page: int = Query(1, ge=1, description="Page number"),
    size: int = Query(10, ge=1, le=100, description="Page size"),
    social_account_id: Optional[str] = Query(None, description="Filter by social account"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> PostListResponse:
    """List all posts for the current user."""
    
    # Build query
    query = select(Post).where(Post.user_id == current_user.id, Post.is_active == True)
    
    if social_account_id:
        query = query.where(Post.social_account_id == social_account_id)
    
    # Get total count
    count_query = select(func.count()).select_from(query.alias())
    total_result = await db.execute(count_query)
    total = total_result.scalar()
    
    # Get paginated results
    query = query.order_by(Post.published_at.desc()).offset((page - 1) * size).limit(size)
    result = await db.execute(query)
    posts = result.scalars().all()
    
    pages = math.ceil(total / size) if total > 0 else 0
    
    return PostListResponse(
        data=[PostResponse.model_validate(post) for post in posts],
        total=total,
        page=page,
        size=size,
        pages=pages
    )


@router.get(
    "/{post_id}",
    response_model=PostResponse,
    summary="Get post",
    description="Get a specific post by ID",
    responses={
        200: {"description": "Post retrieved successfully"},
        401: {"description": "Not authenticated"},
        404: {"description": "Post not found"}
    }
)
async def get_post(
    post_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> PostResponse:
    """Get a specific post."""
    
    result = await db.execute(
        select(Post)
        .where(
            Post.id == post_id,
            Post.user_id == current_user.id,
            Post.is_active == True
        )
    )
    post = result.scalar_one_or_none()
    
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )
    
    return PostResponse.model_validate(post)


@router.put(
    "/{post_id}",
    response_model=PostResponse,
    summary="Update post",
    description="Update a post's information",
    responses={
        200: {"description": "Post updated successfully"},
        401: {"description": "Not authenticated"},
        404: {"description": "Post not found"}
    }
)
async def update_post(
    post_id: str,
    post_data: PostUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> PostResponse:
    """Update a post."""
    
    result = await db.execute(
        select(Post)
        .where(
            Post.id == post_id,
            Post.user_id == current_user.id,
            Post.is_active == True
        )
    )
    post = result.scalar_one_or_none()
    
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )
    
    # Update fields if provided
    if post_data.content:
        post.content = post_data.content
    if post_data.post_type:
        post.post_type = post_data.post_type
    if post_data.post_url is not None:
        post.post_url = post_data.post_url
    
    await db.commit()
    await db.refresh(post)
    
    return PostResponse.model_validate(post)


@router.delete(
    "/{post_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete post",
    description="Delete (soft delete) a post",
    responses={
        204: {"description": "Post deleted successfully"},
        401: {"description": "Not authenticated"},
        404: {"description": "Post not found"}
    }
)
async def delete_post(
    post_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete a post (soft delete)."""
    
    result = await db.execute(
        select(Post)
        .where(
            Post.id == post_id,
            Post.user_id == current_user.id,
            Post.is_active == True
        )
    )
    post = result.scalar_one_or_none()
    
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )
    
    post.is_active = False
    await db.commit()
    
    return None


@router.post(
    "/{post_id}/metrics",
    response_model=EngagementMetricResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Add engagement metrics",
    description="Add engagement metrics for a post",
    responses={
        201: {"description": "Metrics added successfully"},
        401: {"description": "Not authenticated"},
        404: {"description": "Post not found"}
    }
)
async def add_engagement_metrics(
    post_id: str,
    metrics_data: EngagementMetricCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> EngagementMetricResponse:
    """Add engagement metrics for a post."""
    
    # Verify post belongs to user
    result = await db.execute(
        select(Post)
        .where(
            Post.id == post_id,
            Post.user_id == current_user.id,
            Post.is_active == True
        )
    )
    post = result.scalar_one_or_none()
    
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )
    
    # Calculate engagement rate
    total_engagement = metrics_data.likes + metrics_data.comments + metrics_data.shares
    engagement_rate = 0
    if metrics_data.reach > 0:
        engagement_rate = int((total_engagement / metrics_data.reach) * 10000)  # Stored as percentage * 100
    
    metric = EngagementMetric(
        post_id=post_id,
        recorded_at=metrics_data.recorded_at,
        likes=metrics_data.likes,
        comments=metrics_data.comments,
        shares=metrics_data.shares,
        views=metrics_data.views,
        clicks=metrics_data.clicks,
        saves=metrics_data.saves,
        reach=metrics_data.reach,
        impressions=metrics_data.impressions,
        engagement_rate=engagement_rate
    )
    
    # Update post cached metrics
    post.likes_count = metrics_data.likes
    post.comments_count = metrics_data.comments
    post.shares_count = metrics_data.shares
    post.views_count = metrics_data.views
    
    db.add(metric)
    await db.commit()
    await db.refresh(metric)
    
    return EngagementMetricResponse.model_validate(metric)


@router.get(
    "/{post_id}/metrics",
    response_model=EngagementMetricListResponse,
    summary="Get engagement metrics",
    description="Get all engagement metrics for a post",
    responses={
        200: {"description": "Metrics retrieved successfully"},
        401: {"description": "Not authenticated"},
        404: {"description": "Post not found"}
    }
)
async def get_engagement_metrics(
    post_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> EngagementMetricListResponse:
    """Get engagement metrics for a post."""
    
    # Verify post belongs to user
    result = await db.execute(
        select(Post)
        .where(
            Post.id == post_id,
            Post.user_id == current_user.id,
            Post.is_active == True
        )
    )
    post = result.scalar_one_or_none()
    
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )
    
    # Get metrics
    result = await db.execute(
        select(EngagementMetric)
        .where(EngagementMetric.post_id == post_id, EngagementMetric.is_active == True)
        .order_by(EngagementMetric.recorded_at.desc())
    )
    metrics = result.scalars().all()
    
    return EngagementMetricListResponse(
        data=[EngagementMetricResponse.model_validate(metric) for metric in metrics],
        total=len(metrics)
    )
