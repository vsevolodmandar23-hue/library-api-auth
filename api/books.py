from typing import List, Optional
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, Response, status
from api.dependencies import get_book_service, get_current_user
from schemas.book import BookCreate, BookRead, BookStatus, SortField, SortOrder
from services.book_service import BookService

router = APIRouter(prefix="/books", tags=["books"], dependencies=[Depends(get_current_user)])


@router.get("", response_model=List[BookRead], status_code=status.HTTP_200_OK)
async def get_books(
    status_filter: Optional[BookStatus] = None,
    author: Optional[str] = None,
    sort_by: Optional[SortField] = None,
    sort_order: SortOrder = SortOrder.asc,
    service: BookService = Depends(get_book_service),
):
    return await service.get_books(status=status_filter, author=author, sort_by=sort_by, sort_order=sort_order)


@router.get("/{book_id}", response_model=BookRead, status_code=status.HTTP_200_OK)
async def get_book(book_id: UUID, service: BookService = Depends(get_book_service)):
    book = await service.get_book(book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return book


@router.post("", response_model=BookRead, status_code=status.HTTP_201_CREATED)
async def add_book(book: BookCreate, service: BookService = Depends(get_book_service)):
    return await service.add_book(book)


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: UUID, service: BookService = Depends(get_book_service)):
    await service.delete_book(book_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
