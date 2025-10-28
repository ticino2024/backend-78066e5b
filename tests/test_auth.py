"""Authentication endpoint tests."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_register_user(client: AsyncClient, sample_user_data):
    """Test user registration."""
    response = await client.post("/api/v1/auth/register", json=sample_user_data)
    
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == sample_user_data["email"]
    assert data["name"] == sample_user_data["name"]
    assert "id" in data
    assert "password" not in data


@pytest.mark.asyncio
async def test_register_duplicate_email(client: AsyncClient, sample_user_data):
    """Test registration with duplicate email fails."""
    # Register first user
    await client.post("/api/v1/auth/register", json=sample_user_data)
    
    # Try to register with same email
    response = await client.post("/api/v1/auth/register", json=sample_user_data)
    
    assert response.status_code == 409


@pytest.mark.asyncio
async def test_register_invalid_password(client: AsyncClient):
    """Test registration with weak password fails."""
    user_data = {
        "email": "test@example.com",
        "name": "Test User",
        "password": "weak"
    }
    
    response = await client.post("/api/v1/auth/register", json=user_data)
    
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_login(client: AsyncClient, sample_user_data):
    """Test user login."""
    # Register user first
    await client.post("/api/v1/auth/register", json=sample_user_data)
    
    # Login
    response = await client.post("/api/v1/auth/login", json={
        "email": sample_user_data["email"],
        "password": sample_user_data["password"]
    })
    
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data
    assert data["token_type"] == "bearer"


@pytest.mark.asyncio
async def test_login_invalid_credentials(client: AsyncClient, sample_user_data):
    """Test login with invalid credentials fails."""
    # Register user first
    await client.post("/api/v1/auth/register", json=sample_user_data)
    
    # Try to login with wrong password
    response = await client.post("/api/v1/auth/login", json={
        "email": sample_user_data["email"],
        "password": "wrongpassword"
    })
    
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_login_nonexistent_user(client: AsyncClient):
    """Test login with nonexistent user fails."""
    response = await client.post("/api/v1/auth/login", json={
        "email": "nonexistent@example.com",
        "password": "Password123!"
    })
    
    assert response.status_code == 401
