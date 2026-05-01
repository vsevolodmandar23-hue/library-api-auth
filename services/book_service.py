from typing import List, Optional
from uuid import UUID
from repository.book_repository import BookRepository
from schemas.book import BookCreate, BookRead, BookStatus, SortField, SortOrder


class BookService:
    def __init__(self, repository: BookRepository):
        self.repository = repository

    async def get_books(
        self,
        status: Optional[BookStatus] = None,
        author: Optional[str] = None,
        sort_by: Optional[SortField] = None,
        sort_order: SortOrder = SortOrder.asc,
    ) -> List[BookRead]:
        books = await self.repository.get_all()
        result = list(books)

        if status is not None:
            result = [book for book in result if book["status"] == status]
        if author is not None:
            result = [book for book in result if author.lower() in book["author"].lower()]
        if sort_by is not None:
            reverse = sort_order == SortOrder.desc
            result.sort(key=lambda book: book[sort_by.value], reverse=reverse)

        return [BookRead(**book) for book in result]

    async def get_book(self, book_id: UUID) -> Optional[BookRead]:
        book = await self.repository.get_by_id(book_id)
        return BookRead(**book) if book else None

    async def add_book(self, book_create: BookCreate) -> BookRead:
        book = await self.repository.create(book_create.model_dump())
        return BookRead(**book)

    async def delete_book(self, book_id: UUID) -> None:
        await self.repository.delete(book_id)
