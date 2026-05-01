from enum import Enum
from uuid import UUID
from pydantic import BaseModel, Field


class BookStatus(str, Enum):
    available = "available"
    borrowed = "borrowed"


class SortField(str, Enum):
    title = "title"
    release_year = "release_year"


class SortOrder(str, Enum):
    asc = "asc"
    desc = "desc"


class BookCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    author: str = Field(..., min_length=1, max_length=150)
    description: str = Field(..., min_length=1, max_length=2000)
    status: BookStatus
    release_year: int = Field(..., ge=0, le=2100)


class BookRead(BookCreate):
    id: UUID
