# Library API: FastAPI + Token-based authentication

API для бібліотеки з access token, refresh token flow та захищеними books endpoints.

## Auth

Demo user:

- username: `admin`
- password: `admin123`

Endpoints:

- `POST /auth/login` - повертає `access_token` та `refresh_token`
- `POST /auth/refresh` - приймає refresh token і повертає нову пару токенів

Refresh token реалізовано з rotation: старий refresh token після використання стає недійсним.

## Books

Усі `/books` endpoints захищені Bearer access token.

- `GET /books`
- `GET /books/{book_id}`
- `POST /books`
- `DELETE /books/{book_id}` - ідемпотентний

Фільтри:

- `status_filter=available|borrowed`
- `author=<text>`

Сортування:

- `sort_by=title|release_year`
- `sort_order=asc|desc`

## Run

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Swagger UI:

```text
http://localhost:8000/docs
```

## Tests

```bash
pytest
```
