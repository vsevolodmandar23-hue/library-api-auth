import pytest

pytestmark = pytest.mark.asyncio


async def test_login_returns_token_pair(client):
    response = await client.post("/auth/login", json={"username": "admin", "password": "admin123"})
    assert response.status_code == 200
    data = response.json()
    assert data["access_token"]
    assert data["refresh_token"]
    assert data["token_type"] == "bearer"


async def test_login_invalid_credentials(client):
    response = await client.post("/auth/login", json={"username": "admin", "password": "bad"})
    assert response.status_code == 401


async def test_refresh_token_flow_rotates_refresh_token(client):
    login = await client.post("/auth/login", json={"username": "admin", "password": "admin123"})
    refresh_token = login.json()["refresh_token"]

    refreshed = await client.post("/auth/refresh", json={"refresh_token": refresh_token})
    assert refreshed.status_code == 200
    assert refreshed.json()["access_token"]
    assert refreshed.json()["refresh_token"] != refresh_token

    second_use = await client.post("/auth/refresh", json={"refresh_token": refresh_token})
    assert second_use.status_code == 401


async def test_books_are_protected(client):
    response = await client.get("/books")
    assert response.status_code == 403
