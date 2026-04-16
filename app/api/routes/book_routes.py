from fastapi import APIRouter, HTTPException, Query
from app.services import book_service
from app.models.book import BookCreate, BookUpdate, Book
from typing import List, Optional
from fastapi import status

router = APIRouter(prefix="/books", tags=["Books"])

# CREATE
@router.post("/", 
    summary="Create a new book",
    description="Adds a new book to the library. ID must be unique.",
    status_code=status.HTTP_201_CREATED,
    response_model=Book,
    response_description="Book successfully created"
    )

def create(book: BookCreate):
    created = book_service.create_book(book)

    if not created:
        raise HTTPException(status_code=400, detail='Book id already exists')

    return created

# READ ALL
@router.get("/",
    summary="Get all books",
    description="Retrieve all books with optional filters",
    response_model=List[Book],
    response_description="List of books"
    )
def read_all(
    author :Optional[str] = Query(None, description="Filter by author name", example="Bella Mackie"), 
    title: Optional[str] = Query(None, description="Filter by book title", example="Kill")
    ):

    return book_service.get_books_filtered(author, title)

# READ ONE (Path Param)
@router.get(
    "/{book_id}",
    summary="Get a book by ID",
    description="Retrieve a single book by its unique ID",
    response_model=Book,
    response_description="Book details"
)
def read_one(book_id: int):
    book = book_service.get_book(book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

# UPDATE
@router.put("/{book_id}",
    summary="Update a book",
    description="Update the details of an existing book",
    response_model=Book,
    response_description="Updated book details"
)
def update(book_id: int, book: BookUpdate):
    existing=book_service.get_book(book_id)
    if existing is None:
        raise HTTPException(status_code=404, detail="Book not found")
    # updated=book_service.update_book(book_id, book)
    # if updated is None:
    #     raise HTTPException(status_code=404, detail="Book not found")
    # return updated

    
    # update only provided fields
    if book.title is not None:
        existing.title = book.title
    if book.author is not None:
        existing.author = book.author

    return existing

# DELETE
@router.delete("/{book_id}",
    summary="Delete a book",
    description="Remove a book from the library",
    status_code=status.HTTP_204_NO_CONTENT,
    response_description="Deletion confirmation"
)
def delete(book_id: int):
    success = book_service.delete_book(book_id)
    if not success:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"detail": "Book deleted successfully"}
