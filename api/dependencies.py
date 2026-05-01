from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from repository.book_repository import BookRepository
from services.book_service import BookService
from services.auth_service import decode_token

bearer_scheme = HTTPBearer()


async def get_book_service() -> BookService:
    return BookService(BookRepository())


async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme)) -> str:
    payload = await decode_token(credentials.credentials, "access")
    return payload["sub"]
