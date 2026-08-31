from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from model.book import ManageBook


router = APIRouter(
    prefix="/books",
    tags=["Books"]
)

book_db = ManageBook()


# =====================================================
# Request model
# =====================================================

class BookRequest(BaseModel):

    book_name: str = Field(
        min_length=1
    )

    author: str = Field(
        min_length=1
    )

    category: str = Field(
        min_length=1
    )

    quantity: int = Field(
        ge=0
    )


# =====================================================
# GET /books
# =====================================================

@router.get("/")
def get_books():

    return book_db.load_books()


# =====================================================
# POST /books
# =====================================================

@router.post("/")
def create_book(
    book: BookRequest
):

    result = book_db.add_book(
        book.book_name,
        book.author,
        book.category,
        book.quantity
    )

    if result is False:

        raise HTTPException(
            status_code=409,
            detail="Book already exists."
        )

    return {
        "message": "Book added successfully."
    }


# =====================================================
# PUT /books/{id}
# =====================================================

@router.put("/{book_id}")
def update_book(
    book_id: str,
    book: BookRequest
):

    result = book_db.update_book(
        book_id,
        book.book_name,
        book.author,
        book.category,
        book.quantity
    )

    if not result:

        raise HTTPException(
            status_code=404,
            detail="Book not found."
        )

    return {
        "message": "Book updated successfully."
    }

@router.get("/search")
def search_books(search: str = ""):

    return book_db.search_books(search)
# =====================================================
# DELETE /books/{id}
# =====================================================

@router.delete("/{book_id}")
def delete_book(
    book_id: str
):

    result = book_db.delete_book(
        book_id
    )

    if not result:

        raise HTTPException(
            status_code=404,
            detail="Book not found."
        )

    return {
        "message": "Book deleted successfully."
    }


# =====================================================
# Search
# =====================================================

@router.get("/search/{search_text}")
def search_books(
    search_text: str
):

    return book_db.search_books(
        search_text
    )