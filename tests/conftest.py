import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from main import app
from models.book import books_db
from services.auth_service import refresh_token_store


@pytest.fixture(autouse=True)
def clear_state():
    books_db.clear()
    refresh_token_store.clear()


@pytest_asyncio.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac


@pytest_asyncio.fixture
async def auth_headers(client):
    response = await client.post("/auth/login", json={"username": "admin", "password": "admin123"})
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
