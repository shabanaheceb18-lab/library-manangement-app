import json
import re
from pathlib import Path
from functools import wraps


# =========================================================
# Error handling decorator
# =========================================================

def handle_errors(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        try:
            return func(*args, **kwargs)

        except FileNotFoundError:
            raise Exception("books.json file not found.")

        except json.JSONDecodeError:
            raise Exception("books.json contains invalid JSON.")

        except (TypeError, ValueError) as error:
            raise Exception(str(error))

        except Exception as error:
            raise Exception(f"Unexpected error: {error}")

    return wrapper


# =========================================================
# Book
# =========================================================

class Book:

    def __init__(
        self,
        book_id,
        book_name,
        author,
        category,
        quantity
    ):

        self.book_id = book_id
        self.book_name = book_name
        self.author = author
        self.category = category
        self.quantity = quantity

    @property
    def status(self):

        return (
            "Available"
            if self.quantity > 0
            else "Unavailable"
        )

    def to_dict(self):

        return {
            "book_id": self.book_id,
            "book_name": self.book_name,
            "author": self.author,
            "category": self.category,
            "quantity": self.quantity,
            "status": self.status
        }


# =========================================================
# ManageBook
# =========================================================

class ManageBook:

    def __init__(self):

        self.file_path = (
            Path(__file__).resolve().parents[1]
            / "data"
            / "books.json"
        )

    # =====================================================
    # Load
    # =====================================================

    @handle_errors
    def load_books(self):

        if not self.file_path.exists():

            self.save_books([])

        with open(
            self.file_path,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        if not isinstance(data, list):

            raise ValueError(
                "books.json must contain a list."
            )

        return data

    # =====================================================
    # Generator
    # =====================================================

    def book_generator(self):

        books = self.load_books()

        for book in books:

            yield book

    # =====================================================
    # Save
    # =====================================================

    @handle_errors
    def save_books(self, books):

        with open(
            self.file_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                books,
                file,
                indent=4
            )

    # =====================================================
    # Validation
    # =====================================================

    @staticmethod
    def validate_text(
        value,
        field_name
    ):

        value = value.strip()

        if not value:

            raise ValueError(
                f"{field_name} cannot be empty."
            )

        if not re.fullmatch(
            r"[A-Za-z0-9][A-Za-z0-9 .,'-]*",
            value
        ):

            raise ValueError(
                f"Invalid {field_name}."
            )

        return value

    # =====================================================
    # Quantity validation
    # =====================================================

    @staticmethod
    def validate_quantity(quantity):

        try:

            quantity = int(quantity)

        except ValueError:

            raise ValueError(
                "Quantity must be a number."
            )

        if quantity < 0:

            raise ValueError(
                "Quantity cannot be negative."
            )

        return quantity

    # =====================================================
    # Generate ID
    # =====================================================

    @staticmethod
    def generate_id(books):

        ids = (
            int(book["book_id"])
            for book in books
            if str(book["book_id"]).isdigit()
        )

        return max(ids, default=100000) + 1

    # =====================================================
    # Duplicate
    # =====================================================

    def is_duplicate(
        self,
        book_name,
        author,
        books
    ):

        book_name = book_name.lower().strip()
        author = author.lower().strip()

        return any(
            book_name == book["book_name"].lower().strip()
            and
            author == book["author"].lower().strip()
            for book in books
        )

    # =====================================================
    # Add
    # =====================================================

    @handle_errors
    def add_book(
        self,
        book_name,
        author,
        category,
        quantity
    ):

        book_name = self.validate_text(
            book_name,
            "Book name"
        )

        author = self.validate_text(
            author,
            "Author"
        )

        category = self.validate_text(
            category,
            "Category"
        )

        quantity = self.validate_quantity(
            quantity
        )

        books = self.load_books()

        if self.is_duplicate(
            book_name,
            author,
            books
        ):

            return False

        book_id = self.generate_id(books)

        book = Book(
            book_id,
            book_name,
            author,
            category,
            quantity
        )

        books.append(
            book.to_dict()
        )

        self.save_books(books)

        return True

    # =====================================================
    # Search
    # =====================================================

    def search_books(
        self,
        search_text
    ):

        search_text = search_text.lower().strip()

        if not search_text:

            return list(
                self.book_generator()
            )

        return list(
            filter(
                lambda book:
                    search_text in
                    book["book_name"].lower()
                or
                    search_text in
                    book["author"].lower()
                or
                    search_text in
                    book["category"].lower(),
                self.book_generator()
            )
        )

    # =====================================================
    # Update
    # =====================================================

    @handle_errors
    def update_book(
        self,
        book_id,
        book_name,
        author,
        category,
        quantity
    ):

        books = self.load_books()

        for book in books:

            if book["book_id"] == book_id:

                book["book_name"] = self.validate_text(
                    book_name,
                    "Book name"
                )

                book["author"] = self.validate_text(
                    author,
                    "Author"
                )

                book["category"] = self.validate_text(
                    category,
                    "Category"
                )

                book["quantity"] = self.validate_quantity(
                    quantity
                )

                book["status"] = (
                    "Available"
                    if book["quantity"] > 0
                    else "Unavailable"
                )

                self.save_books(books)

                return True

        return False

    # =====================================================
    # Delete
    # =====================================================

    @handle_errors
    def delete_book(self, book_id):

        books = self.load_books()

        updated_books = list(
            filter(
                lambda book:
                    book["book_id"] != book_id,
                books
            )
        )

        if len(updated_books) == len(books):

            return False

        self.save_books(updated_books)

        return True