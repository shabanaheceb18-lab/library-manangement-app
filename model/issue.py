import json
import re
from pathlib import Path
from functools import wraps
from datetime import datetime


# =========================================================
# Decorator for error handling
# =========================================================

def handle_errors(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        try:

            return func(*args, **kwargs)

        except FileNotFoundError:

            raise Exception(
                "Required JSON file not found."
            )

        except json.JSONDecodeError:

            raise Exception(
                "JSON file contains invalid JSON."
            )

        except (TypeError, ValueError) as error:

            raise Exception(
                str(error)
            )

        except Exception as error:

            raise Exception(
                f"Unexpected error: {error}"
            )

    return wrapper


# =========================================================
# Issue Class
# =========================================================

class Issue:

    def __init__(
        self,
        issue_id,
        book_id,
        student_id,
        issue_date,
        return_date=None,
        status="Issued"
    ):

        self.issue_id = issue_id
        self.book_id = book_id
        self.student_id = student_id
        self.issue_date = issue_date
        self.return_date = return_date
        self.status = status

    # =====================================================
    # Convert Object → Dictionary
    # =====================================================

    def to_dict(self):

        return {

            "issue_id": self.issue_id,

            "book_id": self.book_id,

            "student_id": self.student_id,

            "issue_date": self.issue_date,

            "return_date": self.return_date,

            "status": self.status
        }


# =========================================================
# Issue Manager
# =========================================================

class IssueManager:

    def __init__(
        self,
        bookDB=None,
        studentDB=None
    ):

        # -------------------------------------------------
        # Database objects
        # -------------------------------------------------

        self.bookDB = bookDB
        self.studentDB = studentDB

        # -------------------------------------------------
        # issues.json
        # -------------------------------------------------

        self.filePath = (
            Path(__file__).resolve().parents[1]
            / "data"
            / "issues.json"
        )

    # =====================================================
    # LOAD ISSUES
    # =====================================================

    @handle_errors
    def loadIssues(self):

        # Create file if it doesn't exist

        if not self.filePath.exists():

            self.saveIssues([])

        with open(
            self.filePath,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        if not isinstance(data, list):

            raise ValueError(
                "issues.json must contain a list."
            )

        return data

    # =====================================================
    # SAVE ISSUES
    # =====================================================

    @handle_errors
    def saveIssues(self, data):

        # Make sure data directory exists

        self.filePath.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            self.filePath,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4
            )

    # =====================================================
    # NORMALIZE ID
    # =====================================================

    @staticmethod
    def normalize_id(value):

        return str(value).strip()

    # =====================================================
    # VALIDATE ID
    # =====================================================

    @staticmethod
    def validate_id(
        value,
        field_name
    ):

        value = str(value).strip()

        if not value:

            raise ValueError(
                f"{field_name} cannot be empty."
            )

        if not re.fullmatch(
            r"\d+",
            value
        ):

            raise ValueError(
                f"{field_name} must contain only numbers."
            )

        return value

    # =====================================================
    # GENERATE ISSUE ID
    # =====================================================

    def generate_issue_id(
        self,
        issue_list
    ):

        numeric_ids = [

            int(issue["issue_id"])

            for issue in issue_list

            if str(
                issue.get("issue_id", "")
            ).isdigit()
        ]

        return max(
            numeric_ids,
            default=100000
        ) + 1

    # =====================================================
    # FIND BOOK
    # =====================================================

    def find_book(
        self,
        book_id
    ):

        if self.bookDB is None:

            raise ValueError(
                "Book database is not configured."
            )

        books = self.bookDB.loadBook()

        book_id = self.normalize_id(
            book_id
        )

        return next(
            (
                book
                for book in books
                if self.normalize_id(
                    book.get("key")
                ) == book_id
            ),
            None
        )

    # =====================================================
    # FIND STUDENT
    # =====================================================

    def find_student(
        self,
        student_id
    ):

        if self.studentDB is None:

            raise ValueError(
                "Student database is not configured."
            )

        students = self.studentDB.loadStudents()

        student_id = self.normalize_id(
            student_id
        )

        return next(
            (
                student
                for student in students
                if self.normalize_id(
                    student.get("student_id")
                ) == student_id
            ),
            None
        )

    # =====================================================
    # CHECK AVAILABILITY
    # =====================================================

    @handle_errors
    def checkAvailability(
        self,
        book_id
    ):

        book_id = self.validate_id(
            book_id,
            "Book ID"
        )

        book = self.find_book(
            book_id
        )

        # Book doesn't exist

        if book is None:

            raise ValueError(
                "Book not found."
            )

        # -------------------------------------------------
        # Quantity based availability
        # -------------------------------------------------

        quantity = int(
            book.get(
                "quantity",
                0
            )
        )

        if quantity <= 0:

            return False

        # -------------------------------------------------
        # Status based availability
        # -------------------------------------------------

        status = str(
            book.get(
                "status",
                ""
            )
        ).strip().lower()

        if status in (
            "unavailable",
            "out of stock"
        ):

            return False

        return True

    # =====================================================
    # ISSUE BOOK
    # =====================================================

    @handle_errors
    def issueBook(
        self,
        book_id,
        student_id
    ):

        # -------------------------------------------------
        # Validate IDs
        # -------------------------------------------------

        book_id = self.validate_id(
            book_id,
            "Book ID"
        )

        student_id = self.validate_id(
            student_id,
            "Student ID"
        )

        # -------------------------------------------------
        # Check Book
        # -------------------------------------------------

        book = self.find_book(
            book_id
        )

        if book is None:

            raise ValueError(
                "Book not found."
            )

        # -------------------------------------------------
        # Check Student
        # -------------------------------------------------

        student = self.find_student(
            student_id
        )

        if student is None:

            raise ValueError(
                "Student not found."
            )

        # -------------------------------------------------
        # Check Availability
        # -------------------------------------------------

        quantity = int(
            book.get(
                "quantity",
                0
            )
        )

        if quantity <= 0:

            return False

        # -------------------------------------------------
        # Prevent same student from issuing same book
        # -------------------------------------------------

        issue_list = self.loadIssues()

        already_issued = any(

            self.normalize_id(
                issue.get("book_id")
            ) == book_id

            and

            self.normalize_id(
                issue.get("student_id")
            ) == student_id

            and

            str(
                issue.get("status", "")
            ).lower() == "issued"

            for issue in issue_list
        )

        if already_issued:

            raise ValueError(
                "This student already has this book."
            )

        # -------------------------------------------------
        # Generate Issue ID
        # -------------------------------------------------

        issue_id = self.generate_issue_id(
            issue_list
        )

        # -------------------------------------------------
        # Current Date
        # -------------------------------------------------

        issue_date = datetime.now().strftime(
            "%Y-%m-%d"
        )

        # -------------------------------------------------
        # Create Issue Object
        # -------------------------------------------------

        issue = Issue(

            issue_id=issue_id,

            book_id=book_id,

            student_id=student_id,

            issue_date=issue_date,

            return_date=None,

            status="Issued"
        )

        # -------------------------------------------------
        # Add issue record
        # -------------------------------------------------

        issue_list.append(
            issue.to_dict()
        )

        self.saveIssues(
            issue_list
        )

        # -------------------------------------------------
        # Reduce Book Quantity
        # -------------------------------------------------

        book["quantity"] = quantity - 1

        # -------------------------------------------------
        # Update Book Status
        # -------------------------------------------------

        if book["quantity"] <= 0:

            book["status"] = "Unavailable"

        else:

            book["status"] = "Available"

        # -------------------------------------------------
        # Save Books
        # -------------------------------------------------

        books = self.bookDB.loadBook()

        self.bookDB.saveBook(
            books
        )

        return True

    # =====================================================
    # RETURN BOOK
    # =====================================================

    @handle_errors
    def returnBook(
        self,
        issue_id
    ):

        issue_id = self.validate_id(
            issue_id,
            "Issue ID"
        )

        issue_list = self.loadIssues()

        # -------------------------------------------------
        # Find issue
        # -------------------------------------------------

        matched_issue = next(

            (
                issue

                for issue in issue_list

                if self.normalize_id(
                    issue.get("issue_id")
                ) == issue_id
            ),

            None
        )

        if matched_issue is None:

            return False

        # -------------------------------------------------
        # Already returned
        # -------------------------------------------------

        if str(
            matched_issue.get(
                "status",
                ""
            )
        ).lower() == "returned":

            raise ValueError(
                "This book has already been returned."
            )

        # -------------------------------------------------
        # Find Book
        # -------------------------------------------------

        book = self.find_book(
            matched_issue["book_id"]
        )

        if book is None:

            raise ValueError(
                "Book associated with this issue was not found."
            )

        # -------------------------------------------------
        # Return Date
        # -------------------------------------------------

        return_date = datetime.now().strftime(
            "%Y-%m-%d"
        )

        matched_issue["return_date"] = (
            return_date
        )

        matched_issue["status"] = (
            "Returned"
        )

        # -------------------------------------------------
        # Save Issue
        # -------------------------------------------------

        self.saveIssues(
            issue_list
        )

        # -------------------------------------------------
        # Increase Book Quantity
        # -------------------------------------------------

        quantity = int(
            book.get(
                "quantity",
                0
            )
        )

        book["quantity"] = quantity + 1

        # -------------------------------------------------
        # Update Book Status
        # -------------------------------------------------

        book["status"] = "Available"

        # -------------------------------------------------
        # Save Book
        # -------------------------------------------------

        books = self.bookDB.loadBook()

        self.bookDB.saveBook(
            books
        )

        return True

    # =====================================================
    # GET ISSUED BOOKS
    # =====================================================

    @handle_errors
    def getIssuedBooks(self):

        issue_list = self.loadIssues()

        return list(
            filter(
                lambda issue:
                    str(
                        issue.get(
                            "status",
                            ""
                        )
                    ).lower() == "issued",
                issue_list
            )
        )

    # =====================================================
    # GET RETURNED BOOKS
    # =====================================================

    @handle_errors
    def getReturnedBooks(self):

        issue_list = self.loadIssues()

        return list(
            filter(
                lambda issue:
                    str(
                        issue.get(
                            "status",
                            ""
                        )
                    ).lower() == "returned",
                issue_list
            )
        )