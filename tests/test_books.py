import pytest

pytestmark = pytest.mark.asyncio

BOOK_PAYLOAD = {
    "title": "Clean Code",
    "author": "Robert Martin",
    "description": "Programming book",
    "status": "available",
    "release_year": 2008,
}


async def test_add_book_with_access_token(client, auth_headers):
    response = await client.post("/books", json=BOOK_PAYLOAD, headers=auth_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["id"]
    assert data["title"] == BOOK_PAYLOAD["title"]


async def test_get_book_by_id(client, auth_headers):
    created = await client.post("/books", json=BOOK_PAYLOAD, headers=auth_headers)
    book_id = created.json()["id"]

    response = await client.get(f"/books/{book_id}", headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["id"] == book_id


async def test_filter_and_sort_books(client, auth_headers):
    await client.post("/books", json=BOOK_PAYLOAD, headers=auth_headers)
    await client.post(
        "/books",
        json={**BOOK_PAYLOAD, "title": "Domain-Driven Design", "author": "Eric Evans", "release_year": 2003},
        headers=auth_headers,
    )

    response = await client.get("/books?status_filter=available&sort_by=release_year&sort_order=asc", headers=auth_headers)
    assert response.status_code == 200
    titles = [book["title"] for book in response.json()]
    assert titles == ["Domain-Driven Design", "Clean Code"]


async def test_delete_is_idempotent(client, auth_headers):
    created = await client.post("/books", json=BOOK_PAYLOAD, headers=auth_headers)
    book_id = created.json()["id"]

    first_delete = await client.delete(f"/books/{book_id}", headers=auth_headers)
    second_delete = await client.delete(f"/books/{book_id}", headers=auth_headers)

    assert first_delete.status_code == 204
    assert second_delete.status_code == 204
