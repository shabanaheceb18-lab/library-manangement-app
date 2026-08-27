import tkinter as tk
from tkinter import ttk, messagebox

import requests


API_URL = "http://127.0.0.1:8000/books"


class BookManagement:

    def __init__(self, parent):

        self.parent = parent

        self.window = tk.Toplevel(
            parent
        )

        self.window.title(
            "Book Management"
        )

        self.window.geometry(
            "900x600"
        )

        self.create_ui()

        self.load_books()

    # =====================================================
    # UI
    # =====================================================

    def create_ui(self):

        ttk.Label(
            self.window,
            text="Book Management",
            font=("Arial", 20, "bold")
        ).pack(pady=15)

        # Search

        ttk.Label(
            self.window,
            text="Search Book"
        ).pack()

        self.search_entry = ttk.Entry(
            self.window,
            width=50
        )

        self.search_entry.pack(
            pady=5
        )

        self.search_entry.bind(
            "<KeyRelease>",
            self.live_search
        )

        self.result_label = ttk.Label(
            self.window,
            text=""
        )

        self.result_label.pack()

        # Treeview

        frame = ttk.Frame(
            self.window
        )

        frame.pack(
            fill=tk.BOTH,
            expand=True,
            padx=10,
            pady=10
        )

        columns = (
            "book_id",
            "book_name",
            "author",
            "category",
            "quantity",
            "status"
        )

        self.tree = ttk.Treeview(
            frame,
            columns=columns,
            show="headings"
        )

        headings = {
            "book_id": "ID",
            "book_name": "Book Name",
            "author": "Author",
            "category": "Category",
            "quantity": "Quantity",
            "status": "Status"
        }

        widths = {
            "book_id": 80,
            "book_name": 180,
            "author": 150,
            "category": 130,
            "quantity": 80,
            "status": 100
        }

        for column in columns:

            self.tree.heading(
                column,
                text=headings[column]
            )

            self.tree.column(
                column,
                width=widths[column]
            )

        scrollbar = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.tree.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True
        )

        scrollbar.pack(
            side=tk.RIGHT,
            fill=tk.Y
        )

        # Buttons

        button_frame = ttk.Frame(
            self.window
        )

        button_frame.pack(
            pady=10
        )

        ttk.Button(
            button_frame,
            text="Add Book",
            command=self.add_book
        ).pack(
            side=tk.LEFT,
            padx=5
        )

        ttk.Button(
            button_frame,
            text="Update Book",
            command=self.update_book
        ).pack(
            side=tk.LEFT,
            padx=5
        )

        ttk.Button(
            button_frame,
            text="Delete Book",
            command=self.delete_book
        ).pack(
            side=tk.LEFT,
            padx=5
        )

        ttk.Button(
            button_frame,
            text="Refresh",
            command=self.load_books
        ).pack(
            side=tk.LEFT,
            padx=5
        )

    # =====================================================
    # API GET
    # =====================================================

    def load_books(self):

        try:

            response = requests.get(
                API_URL + "/",
                timeout=5
            )

            response.raise_for_status()

            self.books = response.json()

            self.display_books(
                self.books
            )

        except requests.RequestException as error:

            messagebox.showerror(
                "API Error",
                f"Cannot connect to server:\n{error}",
                parent=self.window
            )

    # =====================================================
    # Display
    # =====================================================

    def display_books(
        self,
        books
    ):

        for item in self.tree.get_children():

            self.tree.delete(item)

        for book in books:

            self.tree.insert(
                "",
                tk.END,
                values=(
                    book["book_id"],
                    book["book_name"],
                    book["author"],
                    book["category"],
                    book["quantity"],
                    book["status"]
                )
            )

        self.result_label.config(
            text=f"{len(books)} book(s) found"
        )

    # =====================================================
    # Live search
    # =====================================================

    def live_search(
        self,
        event=None
    ):

        search_text = (
            self.search_entry
            .get()
            .strip()
            .lower()
        )

        if not search_text:

            self.display_books(
                self.books
            )

            return

        matched_books = list(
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
                self.books
            )
        )

        self.display_books(
            matched_books
        )

    # =====================================================
    # Add
    # =====================================================

    def add_book(self):

        messagebox.showinfo(
            "Add Book",
            "Add Book form will be implemented here.",
            parent=self.window
        )

    # =====================================================
    # Update
    # =====================================================

    def update_book(self):

        messagebox.showinfo(
            "Update Book",
            "Select a book and update it.",
            parent=self.window
        )

    # =====================================================
    # Delete
    # =====================================================

    def delete_book(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "Select Book",
                "Please select a book.",
                parent=self.window
            )

            return

        values = self.tree.item(
            selected[0]
        )["values"]

        book_id = int(values[0])

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Delete selected book?",
            parent=self.window
        )

        if not confirm:

            return

        try:

            response = requests.delete(
                f"{API_URL}/{book_id}",
                timeout=5
            )

            response.raise_for_status()

            messagebox.showinfo(
                "Success",
                "Book deleted successfully.",
                parent=self.window
            )

            self.load_books()

        except requests.RequestException as error:

            messagebox.showerror(
                "API Error",
                str(error),
                parent=self.window
            )