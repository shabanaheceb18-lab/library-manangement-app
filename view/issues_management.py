import tkinter as tk
from tkinter import ttk, messagebox
class IssueManagementApp:

    def __init__(
        self,
        root,
        issueDB,
        bookDB,
        studentDB
    ):

        self.root = root

        self.issueDB = issueDB
        self.bookDB = bookDB
        self.studentDB = studentDB

        # Create separate window
        self.window = tk.Toplevel(
            self.root
        )

        self.window.title(
            "Issue & Return Management"
        )

        self.window.geometry(
            "700x500"
        )

        self.create_dashboard()

    # =====================================================
    # Issue Dashboard
    # =====================================================

    def create_dashboard(self):

        for widget in self.window.winfo_children():

            widget.destroy()

        ttk.Label(
            self.window,
            text="Book Issue & Return Management",
            font=("Arial", 22, "bold")
        ).pack(
            pady=30
        )

        # ---------------------------------------------
        # Issue Book
        # ---------------------------------------------

        ttk.Button(
            self.window,
            text="Issue Book",
            width=30,
            command=self.issue_book
        ).pack(
            pady=10
        )

        # ---------------------------------------------
        # Return Book
        # ---------------------------------------------

        ttk.Button(
            self.window,
            text="Return Book",
            width=30,
            command=self.return_book
        ).pack(
            pady=10
        )

        # ---------------------------------------------
        # Check Availability
        # ---------------------------------------------

        ttk.Button(
            self.window,
            text="Check Availability",
            width=30,
            command=self.check_availability
        ).pack(
            pady=10
        )

        # ---------------------------------------------
        # Track Issued Books
        # ---------------------------------------------

        ttk.Button(
            self.window,
            text="Track Issued Books",
            width=30,
            command=self.track_issued_books
        ).pack(
            pady=10
        )

        # ---------------------------------------------
        # Close
        # ---------------------------------------------

        ttk.Button(
            self.window,
            text="Close",
            width=30,
            command=self.window.destroy
        ).pack(
            pady=20
        )

    # =====================================================
    # ISSUE BOOK
    # =====================================================

    def issue_book(self):

        window = tk.Toplevel(
            self.window
        )

        window.title(
            "Issue Book"
        )

        window.geometry(
            "450x350"
        )

        # Title
        ttk.Label(
            window,
            text="Issue Book",
            font=("Arial", 20, "bold")
        ).pack(
            pady=20
        )

        # Book ID
        ttk.Label(
            window,
            text="Book ID"
        ).pack(
            pady=(10, 2)
        )

        book_entry = ttk.Entry(
            window,
            width=30
        )

        book_entry.pack(
            pady=5
        )

        # Student ID
        ttk.Label(
            window,
            text="Student ID"
        ).pack(
            pady=(10, 2)
        )

        student_entry = ttk.Entry(
            window,
            width=30
        )

        student_entry.pack(
            pady=5
        )

        # Issue Action
        def issue():

            book_id = book_entry.get().strip()
            student_id = student_entry.get().strip()

            # Validate input
            if not book_id:

                messagebox.showwarning(
                    "Validation",
                    "Please enter Book ID.",
                    parent=window
                )

                book_entry.focus()

                return

            if not student_id:

                messagebox.showwarning(
                    "Validation",
                    "Please enter Student ID.",
                    parent=window
                )

                student_entry.focus()

                return

            try:
                result = self.issueDB.issueBook(
                    book_id,
                    student_id
                )

                if result is False:
                    messagebox.showwarning(
                        "Unavailable",
                        "Book is not available.",
                        parent=window
                    )

                    return

                messagebox.showinfo(
                    "Success",
                    "Book issued successfully.",
                    parent=window
                )
                

                window.destroy()

            except Exception as error:

                messagebox.showerror(
                    "Issue Book",
                    str(error),
                    parent=window
                )

        # -------------------------------------------------
        # Button
        # -------------------------------------------------

        ttk.Button(
            window,
            text="Issue Book",
            width=25,
            command=issue
        ).pack(
            pady=25
        )

    # RETURN BOOK
    def return_book(self):

        window = tk.Toplevel(
            self.window
        )

        window.title(
            "Return Book"
        )

        window.geometry(
            "450x300"
        )

        # -------------------------------------------------
        # Title
        # -------------------------------------------------

        ttk.Label(
            window,
            text="Return Book",
            font=("Arial", 20, "bold")
        ).pack(
            pady=20
        )

        # -------------------------------------------------
        # Issue ID
        # -------------------------------------------------

        ttk.Label(
            window,
            text="Issue ID"
        ).pack(
            pady=(10, 2)
        )

        issue_entry = ttk.Entry(
            window,
            width=30
        )

        issue_entry.pack(
            pady=10
        )

        # -------------------------------------------------
        # Return Action
        # -------------------------------------------------

        def return_book_action():

            issue_id = issue_entry.get().strip()

            if not issue_id:

                messagebox.showwarning(
                    "Validation",
                    "Please enter Issue ID.",
                    parent=window
                )

                issue_entry.focus()

                return

            try:

                result = self.issueDB.returnBook(
                    issue_id
                )

                if result is False:

                    messagebox.showerror(
                        "Return Book",
                        "Issue record not found.",
                        parent=window
                    )

                    return

                messagebox.showinfo(
                    "Success",
                    "Book returned successfully.",
                    parent=window
                )

                window.destroy()

            except Exception as error:

                messagebox.showerror(
                    "Return Book",
                    str(error),
                    parent=window
                )

        # Button
        ttk.Button(
            window,
            text="Return Book",
            width=25,
            command=return_book_action
        ).pack(
            pady=25
        )
        
    # CHECK AVAILABILITY
    def check_availability(self):

        window = tk.Toplevel(
            self.window
        )

        window.title(
            "Check Book Availability"
        )

        window.geometry(
            "450x300"
        )

        # -------------------------------------------------
        # Title
        # -------------------------------------------------

        ttk.Label(
            window,
            text="Check Book Availability",
            font=("Arial", 18, "bold")
        ).pack(
            pady=20
        )

        # -------------------------------------------------
        # Book ID
        # -------------------------------------------------

        ttk.Label(
            window,
            text="Book ID"
        ).pack(
            pady=(10, 2)
        )

        book_entry = ttk.Entry(
            window,
            width=30
        )

        book_entry.pack(
            pady=10
        )

        # -------------------------------------------------
        # Result
        # -------------------------------------------------

        result_label = ttk.Label(
            window,
            text="",
            font=("Arial", 13, "bold")
        )

        result_label.pack(
            pady=15
        )

        # -------------------------------------------------
        # Check Action
        # -------------------------------------------------

        def check():

            book_id = book_entry.get().strip()

            if not book_id:

                messagebox.showwarning(
                    "Validation",
                    "Please enter Book ID.",
                    parent=window
                )

                book_entry.focus()

                return

            try:

                available = self.issueDB.checkAvailability(
                    book_id
                )

                if available:

                    result_label.config(
                        text="Book is AVAILABLE"
                    )

                else:

                    result_label.config(
                        text="Book is NOT AVAILABLE"
                    )

            except Exception as error:

                messagebox.showerror(
                    "Availability",
                    str(error),
                    parent=window
                )

        # -------------------------------------------------
        # Button
        # -------------------------------------------------

        ttk.Button(
            window,
            text="Check Availability",
            width=25,
            command=check
        ).pack(
            pady=10
        )

    # TRACK ISSUED BOOKS
    def track_issued_books(self):

        window = tk.Toplevel(
            self.window
        )

        window.title(
            "Track Issued Books"
        )

        window.geometry(
            "850x500"
        )

        # -------------------------------------------------
        # Title
        # -------------------------------------------------

        ttk.Label(
            window,
            text="Currently Issued Books",
            font=("Arial", 20, "bold")
        ).pack(
            pady=20
        )

        # -------------------------------------------------
        # Frame
        # -------------------------------------------------

        table_frame = ttk.Frame(
            window
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # -------------------------------------------------
        # Columns
        # -------------------------------------------------

        columns = (
            "issue_id",
            "book_id",
            "student_id",
            "issue_date",
            "return_date",
            "status"
        )

        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        # -------------------------------------------------
        # Headings
        # -------------------------------------------------

        tree.heading(
            "issue_id",
            text="Issue ID"
        )

        tree.heading(
            "book_id",
            text="Book ID"
        )

        tree.heading(
            "student_id",
            text="Student ID"
        )

        tree.heading(
            "issue_date",
            text="Issue Date"
        )

        tree.heading(
            "return_date",
            text="Return Date"
        )

        tree.heading(
            "status",
            text="Status"
        )

        # -------------------------------------------------
        # Column Width
        # -------------------------------------------------

        tree.column(
            "issue_id",
            width=100,
            anchor="center"
        )

        tree.column(
            "book_id",
            width=100,
            anchor="center"
        )

        tree.column(
            "student_id",
            width=100,
            anchor="center"
        )

        tree.column(
            "issue_date",
            width=120,
            anchor="center"
        )

        tree.column(
            "return_date",
            width=120,
            anchor="center"
        )

        tree.column(
            "status",
            width=100,
            anchor="center"
        )

        # -------------------------------------------------
        # Scrollbar
        # -------------------------------------------------

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=tree.yview
        )

        tree.configure(
            yscrollcommand=scrollbar.set
        )

        tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        # -------------------------------------------------
        # Load Issued Books
        # -------------------------------------------------

        try:

            issued_books = (
                self.issueDB.getIssuedBooks()
            )

            for issue in issued_books:

                tree.insert(
                    "",
                    "end",
                    values=(
                        issue.get("issue_id"),
                        issue.get("book_id"),
                        issue.get("student_id"),
                        issue.get("issue_date"),
                        issue.get("return_date") or "-",
                        issue.get("status")
                    )
                )

            # -------------------------------------------------
            # Empty result
            # -------------------------------------------------

            if not issued_books:

                messagebox.showinfo(
                    "Issued Books",
                    "No books are currently issued.",
                    parent=window
                )

        except Exception as error:

            messagebox.showerror(
                "Issued Books",
                str(error),
                parent=window
            )
