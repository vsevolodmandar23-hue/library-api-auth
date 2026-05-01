from datetime import datetime, timedelta, timezone
from typing import Literal
from uuid import uuid4
import jwt
from fastapi import HTTPException, status

SECRET_KEY = "change-me-in-production-please-use-env-secret"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 15
REFRESH_TOKEN_EXPIRE_DAYS = 7

# Demo user store for lab work. In production, keep users in DB and hash passwords.
DEMO_USERS = {"admin": "admin123"}
refresh_token_store: set[str] = set()


def _create_token(username: str, token_type: Literal["access", "refresh"], expires_delta: timedelta) -> str:
    now = datetime.now(timezone.utc)
    payload = {
        "sub": username,
        "type": token_type,
        "iat": now,
        "exp": now + expires_delta,
        "jti": str(uuid4()),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


async def authenticate_user(username: str, password: str) -> bool:
    return DEMO_USERS.get(username) == password


async def create_token_pair(username: str) -> dict:
    access_token = _create_token(username, "access", timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    refresh_token = _create_token(username, "refresh", timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS))
    refresh_token_store.add(refresh_token)
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
    }


async def decode_token(token: str, expected_type: Literal["access", "refresh"]) -> dict:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token expired") from exc
    except jwt.PyJWTError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token") from exc

    if payload.get("type") != expected_type:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token type")
    return payload


async def refresh_tokens(refresh_token: str) -> dict:
    if refresh_token not in refresh_token_store:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token revoked or invalid")
    payload = await decode_token(refresh_token, "refresh")

    # Rotation: old refresh token becomes invalid, new pair is issued.
    refresh_token_store.remove(refresh_token)
    return await create_token_pair(payload["sub"])
