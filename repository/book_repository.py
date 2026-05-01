from typing import Dict, List, Optional
from uuid import UUID, uuid4
from models.book import books_db


class BookRepository:
    def __init__(self, storage: List[Dict] | None = None):
        self.storage = books_db if storage is None else storage

    async def get_all(self) -> List[Dict]:
        return self.storage

    async def get_by_id(self, book_id: UUID) -> Optional[Dict]:
        return next((book for book in self.storage if book["id"] == book_id), None)

    async def create(self, data: Dict) -> Dict:
        book = {"id": uuid4(), **data}
        self.storage.append(book)
        return book

    async def delete(self, book_id: UUID) -> None:
        self.storage[:] = [book for book in self.storage if book["id"] != book_id]
