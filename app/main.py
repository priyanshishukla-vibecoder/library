from fastapi import FastAPI
from app.api.routes import book_routes

app = FastAPI(tite="Library API", description="API for managing books in a library")

app.include_router(book_routes.router)
