from fastapi import FastAPI
from api.auth import router as auth_router
from api.books import router as books_router

app = FastAPI(title="Library API with Token Authentication")
app.include_router(auth_router)
app.include_router(books_router)


@app.get("/health")
async def health_check():
    return {"status": "ok"}
