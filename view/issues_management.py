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
            text="Issue & Return Management",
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

        messagebox.showinfo(
            "Issue Book",
            "Issue Book screen",
            parent=self.window
        )

    # =====================================================
    # RETURN BOOK
    # =====================================================

    def return_book(self):

        messagebox.showinfo(
            "Return Book",
            "Return Book screen",
            parent=self.window
        )

    # =====================================================
    # CHECK AVAILABILITY
    # =====================================================

    def check_availability(self):

        messagebox.showinfo(
            "Availability",
            "Check Availability screen",
            parent=self.window
        )

    # =====================================================
    # TRACK ISSUED BOOKS
    # =====================================================

    def track_issued_books(self):

        messagebox.showinfo(
            "Issued Books",
            "Track Issued Books screen",
            parent=self.window
        )