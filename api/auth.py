from fastapi import APIRouter, HTTPException, status
from schemas.auth import LoginRequest, RefreshRequest, TokenPair
from services.auth_service import authenticate_user, create_token_pair, refresh_tokens

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenPair, status_code=status.HTTP_200_OK)
async def login(credentials: LoginRequest):
    if not await authenticate_user(credentials.username, credentials.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    return await create_token_pair(credentials.username)


@router.post("/refresh", response_model=TokenPair, status_code=status.HTTP_200_OK)
async def refresh_token(data: RefreshRequest):
    return await refresh_tokens(data.refresh_token)
