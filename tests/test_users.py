"""User endpoint tests."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_get_current_user(authenticated_client: AsyncClient):
    """Test getting current user information."""
    response = await authenticated_client.get("/api/v1/users/me")
    
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert "email" in data
    assert "name" in data
    assert "password" not in data


@pytest.mark.asyncio
async def test_get_current_user_unauthenticated(client: AsyncClient):
    """Test getting current user without authentication fails."""
    response = await client.get("/api/v1/users/me")
    
    assert response.status_code == 403


@pytest.mark.asyncio
async def test_update_current_user(authenticated_client: AsyncClient):
    """Test updating current user information."""
    update_data = {
        "name": "Updated Name"
    }
    
    response = await authenticated_client.put("/api/v1/users/me", json=update_data)
    
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Name"


@pytest.mark.asyncio
async def test_update_current_user_email(authenticated_client: AsyncClient):
    """Test updating current user email."""
    update_data = {
        "email": "newemail@example.com"
    }
    
    response = await authenticated_client.put("/api/v1/users/me", json=update_data)
    
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "newemail@example.com"
