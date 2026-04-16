from app.models.book import Book, BookCreate, BookUpdate
import json

FILE="books.json"

# load data
def load_Data():
    try:
        with open(FILE, "r") as f:
            return [Book(**b) for b in json.load(f)]
    except FileNotFoundError:
        return []
# save data
def save_books(books):
    with open(FILE, "w") as f:
        json.dump([b.dict() for b in books], f, indent=4)

books = load_Data()

def create_book(book: Book):

    #check if book with same id already exists
    for b in books:
        if b.id == book.id:
            return None
    books.append(book)
    save_books(books)
    return book

def get_books():
    return books

def get_books_filtered(author=None, title=None):
    result = books
    if author: result= [b for b in result if author.lower() in b.author.lower()]
    if title: result= [b for b in result if title.lower() in b.title.lower()]
    return result

def get_book(book_id:int):
    for book in books:
        if book.id == book_id:
            return book
    return None

# def update_book(book_id:int, updated_book: BookUpdate):
#     for i, book in enumerate(books):
#         if book.id == book_id:
#             books[i] = updated_book

#             return updated_book
#     return None

def update_book(book_id: int, updated_data: dict):
    for book in books:
        if book.id == book_id:
            for key, value in updated_data.items():
                setattr(book, key, value)
            save_books(books)
            return book
    return None

def delete_book(book_id:int):
    for book in books:
        if book.id == book_id:
            books.remove(book)
            save_books(books)
            return True
    return False