"""Analytics endpoints."""

from datetime import datetime, timedelta
from typing import Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.db.session import get_db
from app.db.models.user import User
from app.db.models.post import Post
from app.db.models.social_account import SocialAccount
from app.db.models.engagement_metric import EngagementMetric
from app.schemas.analytics import (
    AnalyticsOverview,
    AnalyticsEngagementResponse,
    AnalyticsPerformanceResponse,
    PlatformPerformance,
    EngagementTrend,
    ContentPerformance
)
from app.core.security import get_current_user

router = APIRouter()


@router.get(
    "/overview",
    response_model=AnalyticsOverview,
    summary="Get analytics overview",
    description="Get overview of analytics metrics for a time period",
    responses={
        200: {"description": "Analytics overview retrieved successfully"},
        401: {"description": "Not authenticated"}
    }
)
async def get_analytics_overview(
    start_date: Optional[datetime] = Query(None, description="Start date for analytics"),
    end_date: Optional[datetime] = Query(None, description="End date for analytics"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> AnalyticsOverview:
    """Get analytics overview."""
    
    # Default to last 30 days if not specified
    if not end_date:
        end_date = datetime.utcnow()
    if not start_date:
        start_date = end_date - timedelta(days=30)
    
    # Get posts in the period
    posts_query = select(Post).where(
        Post.user_id == current_user.id,
        Post.is_active == True,
        Post.published_at >= start_date,
        Post.published_at <= end_date
    )
    posts_result = await db.execute(posts_query)
    posts = posts_result.scalars().all()
    
    total_posts = len(posts)
    total_likes = sum(post.likes_count for post in posts)
    total_comments = sum(post.comments_count for post in posts)
    total_shares = sum(post.shares_count for post in posts)
    total_views = sum(post.views_count for post in posts)
    
    # Get latest metrics for engagement rate calculation
    post_ids = [post.id for post in posts]
    if post_ids:
        metrics_query = select(EngagementMetric).where(
            EngagementMetric.post_id.in_(post_ids),
            EngagementMetric.is_active == True
        )
        metrics_result = await db.execute(metrics_query)
        metrics = metrics_result.scalars().all()
        
        total_reach = sum(metric.reach for metric in metrics)
        total_impressions = sum(metric.impressions for metric in metrics)
        
        # Calculate average engagement rate
        if metrics:
            avg_engagement_rate = sum(metric.engagement_rate for metric in metrics) / len(metrics) / 100
        else:
            avg_engagement_rate = 0.0
    else:
        total_reach = 0
        total_impressions = 0
        avg_engagement_rate = 0.0
    
    return AnalyticsOverview(
        total_posts=total_posts,
        total_likes=total_likes,
        total_comments=total_comments,
        total_shares=total_shares,
        total_views=total_views,
        avg_engagement_rate=avg_engagement_rate,
        total_reach=total_reach,
        total_impressions=total_impressions,
        period_start=start_date,
        period_end=end_date
    )


@router.get(
    "/engagement",
    response_model=AnalyticsEngagementResponse,
    summary="Get engagement analytics",
    description="Get detailed engagement analytics including trends and platform performance",
    responses={
        200: {"description": "Engagement analytics retrieved successfully"},
        401: {"description": "Not authenticated"}
    }
)
async def get_engagement_analytics(
    start_date: Optional[datetime] = Query(None, description="Start date for analytics"),
    end_date: Optional[datetime] = Query(None, description="End date for analytics"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> AnalyticsEngagementResponse:
    """Get engagement analytics."""
    
    # Default to last 30 days if not specified
    if not end_date:
        end_date = datetime.utcnow()
    if not start_date:
        start_date = end_date - timedelta(days=30)
    
    # Get overview
    overview = await get_analytics_overview(start_date, end_date, current_user, db)
    
    # Get platform performance
    platform_performances = []
    
    # Get all social accounts
    accounts_query = select(SocialAccount).where(
        SocialAccount.user_id == current_user.id,
        SocialAccount.is_active == True
    )
    accounts_result = await db.execute(accounts_query)
    accounts = accounts_result.scalars().all()
    
    for account in accounts:
        posts_query = select(Post).where(
            Post.social_account_id == account.id,
            Post.is_active == True,
            Post.published_at >= start_date,
            Post.published_at <= end_date
        )
        posts_result = await db.execute(posts_query)
        posts = posts_result.scalars().all()
        
        if posts:
            posts_count = len(posts)
            total_engagement = sum(
                post.likes_count + post.comments_count + post.shares_count
                for post in posts
            )
            
            # Get metrics for engagement rate
            post_ids = [post.id for post in posts]
            metrics_query = select(EngagementMetric).where(
                EngagementMetric.post_id.in_(post_ids),
                EngagementMetric.is_active == True
            )
            metrics_result = await db.execute(metrics_query)
            metrics = metrics_result.scalars().all()
            
            avg_engagement_rate = 0.0
            if metrics:
                avg_engagement_rate = sum(metric.engagement_rate for metric in metrics) / len(metrics) / 100
            
            # Find best performing post
            best_post = max(posts, key=lambda p: p.likes_count + p.comments_count + p.shares_count)
            
            platform_performances.append(PlatformPerformance(
                platform=account.platform,
                posts_count=posts_count,
                total_engagement=total_engagement,
                avg_engagement_rate=avg_engagement_rate,
                best_performing_post_id=best_post.id
            ))
    
    # Get engagement trends (daily aggregation)
    engagement_trends = []
    current_date = start_date
    
    while current_date <= end_date:
        next_date = current_date + timedelta(days=1)
        
        posts_query = select(Post).where(
            Post.user_id == current_user.id,
            Post.is_active == True,
            Post.published_at >= current_date,
            Post.published_at < next_date
        )
        posts_result = await db.execute(posts_query)
        posts = posts_result.scalars().all()
        
        daily_likes = sum(post.likes_count for post in posts)
        daily_comments = sum(post.comments_count for post in posts)
        daily_shares = sum(post.shares_count for post in posts)
        daily_views = sum(post.views_count for post in posts)
        
        # Calculate daily engagement rate
        post_ids = [post.id for post in posts]
        if post_ids:
            metrics_query = select(EngagementMetric).where(
                EngagementMetric.post_id.in_(post_ids),
                EngagementMetric.is_active == True
            )
            metrics_result = await db.execute(metrics_query)
            metrics = metrics_result.scalars().all()
            
            if metrics:
                daily_engagement_rate = sum(metric.engagement_rate for metric in metrics) / len(metrics) / 100
            else:
                daily_engagement_rate = 0.0
        else:
            daily_engagement_rate = 0.0
        
        engagement_trends.append(EngagementTrend(
            date=current_date,
            likes=daily_likes,
            comments=daily_comments,
            shares=daily_shares,
            views=daily_views,
            engagement_rate=daily_engagement_rate
        ))
        
        current_date = next_date
    
    return AnalyticsEngagementResponse(
        overview=overview,
        platform_performance=platform_performances,
        engagement_trends=engagement_trends
    )


@router.get(
    "/performance",
    response_model=AnalyticsPerformanceResponse,
    summary="Get performance analytics",
    description="Get content performance analytics by post type",
    responses={
        200: {"description": "Performance analytics retrieved successfully"},
        401: {"description": "Not authenticated"}
    }
)
async def get_performance_analytics(
    start_date: Optional[datetime] = Query(None, description="Start date for analytics"),
    end_date: Optional[datetime] = Query(None, description="End date for analytics"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> AnalyticsPerformanceResponse:
    """Get performance analytics."""
    
    # Default to last 30 days if not specified
    if not end_date:
        end_date = datetime.utcnow()
    if not start_date:
        start_date = end_date - timedelta(days=30)
    
    # Get posts in the period
    posts_query = select(Post).where(
        Post.user_id == current_user.id,
        Post.is_active == True,
        Post.published_at >= start_date,
        Post.published_at <= end_date
    )
    posts_result = await db.execute(posts_query)
    posts = posts_result.scalars().all()
    
    # Group by post type
    post_types = {}
    for post in posts:
        if post.post_type not in post_types:
            post_types[post.post_type] = []
        post_types[post.post_type].append(post)
    
    # Calculate performance by content type
    content_performance = []
    for post_type, type_posts in post_types.items():
        posts_count = len(type_posts)
        avg_likes = sum(post.likes_count for post in type_posts) / posts_count
        avg_comments = sum(post.comments_count for post in type_posts) / posts_count
        avg_shares = sum(post.shares_count for post in type_posts) / posts_count
        
        # Get metrics for engagement rate
        post_ids = [post.id for post in type_posts]
        metrics_query = select(EngagementMetric).where(
            EngagementMetric.post_id.in_(post_ids),
            EngagementMetric.is_active == True
        )
        metrics_result = await db.execute(metrics_query)
        metrics = metrics_result.scalars().all()
        
        avg_engagement_rate = 0.0
        if metrics:
            avg_engagement_rate = sum(metric.engagement_rate for metric in metrics) / len(metrics) / 100
        
        content_performance.append(ContentPerformance(
            post_type=post_type,
            posts_count=posts_count,
            avg_likes=avg_likes,
            avg_comments=avg_comments,
            avg_shares=avg_shares,
            avg_engagement_rate=avg_engagement_rate
        ))
    
    # Get top performing posts
    top_posts = sorted(
        posts,
        key=lambda p: p.likes_count + p.comments_count + p.shares_count,
        reverse=True
    )[:10]
    
    from app.schemas.post import PostResponse
    
    return AnalyticsPerformanceResponse(
        content_performance=content_performance,
        top_posts=[PostResponse.model_validate(post) for post in top_posts],
        period_start=start_date,
        period_end=end_date
    )
