import tkinter as tk
from tkinter import ttk, messagebox

import requests

API_URL = "http://127.0.0.1:8000/books"

class BookManagement:
    def __init__(self, parent):
        self.parent = parent

        self.window = tk.Toplevel(parent)

        self.window.title("Book Management")

        self.window.geometry("900x600")

        self.create_ui()
        self.load_books()

    # =====================================================
    # UI
    # =====================================================

    def create_ui(self):
        ttk.Label(self.window, text="Book Management", font=("Arial", 20, "bold")).pack(
            pady=15
        )

        # Search

        ttk.Label(self.window, text="Search Book").pack()

        self.search_entry = ttk.Entry(self.window, width=50)

        self.search_entry.pack(pady=5)

        self.search_entry.bind("<KeyRelease>", self.live_search)

        self.result_label = ttk.Label(self.window, text="")

        self.result_label.pack()

        # Treeview

        frame = ttk.Frame(self.window)

        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        columns = ("book_id", "book_name", "author", "category", "quantity", "status")

        self.tree = ttk.Treeview(frame, columns=columns, show="headings")

        headings = {
            "book_id": "ID",
            "book_name": "Book Name",
            "author": "Author",
            "category": "Category",
            "quantity": "Quantity",
            "status": "Status",
        }

        widths = {
            "book_id": 80,
            "book_name": 180,
            "author": 150,
            "category": 130,
            "quantity": 80,
            "status": 100,
        }

        for column in columns:

            self.tree.heading(column, text=headings[column])

            self.tree.column(column, width=widths[column])

        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=self.tree.yview)

        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Buttons

        button_frame = ttk.Frame(self.window)

        button_frame.pack(pady=10)

        ttk.Button(button_frame, text="Add Book", command=self.add_book).pack(
            side=tk.LEFT, padx=5
        )

        ttk.Button(button_frame, text="Update Book", command=self.update_book).pack(
            side=tk.LEFT, padx=5
        )

        ttk.Button(button_frame, text="Delete Book", command=self.delete_book).pack(
            side=tk.LEFT, padx=5
        )

        ttk.Button(button_frame, text="Refresh", command=self.load_books).pack(
            side=tk.LEFT, padx=5
        )

    # =====================================================
    # API GET
    # =====================================================

    def load_books(self):
        try:
            response = requests.get(API_URL + "/", timeout=5)

            response.raise_for_status()
            self.books = response.json()
            self.display_books(self.books)

        except requests.RequestException as error:
            messagebox.showerror(
                "API Error", f"Cannot connect to server:\n{error}", parent=self.window
            )

    # =====================================================
    # Display
    # =====================================================

    def display_books(self, books):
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
                    book["status"],
                ),
            )

        self.result_label.config(text=f"{len(books)} book(s) found")

    # =====================================================
    # Live search
    # =====================================================

    def live_search(self, event=None):
        search_text = self.search_entry.get().strip().lower()

        if not search_text:

            self.display_books(self.books)

            return

        matched_books = list(
            filter(
                lambda book: search_text in book["book_name"].lower()
                or search_text in book["author"].lower()
                or search_text in book["category"].lower(),
                self.books,
            )
        )

        self.display_books(matched_books)

    # =====================================================
    # Add
    # =====================================================

    def add_book(self):
        self.clear_window()
        
        ttk.Label(self.window, text="Add Book Details", font=("Arial", 22, "bold")).pack(
            pady=20
        )
        
        ttk.Label(self.window, text="Book name").pack()
        book_name_entry = ttk.Entry(self.window, width=40)
        book_name_entry.pack(pady=5)
        
        ttk.Label(self.window, text="Author").pack()
        author_entry = ttk.Entry(self.window, width=40)
        author_entry.pack(pady=5)
        
        ttk.Label(self.window, text="category").pack()
        category_entry = ttk.Entry(self.window, width=40)
        category_entry.pack(pady=5)
        
        ttk.Label(self.window, text="quantity").pack()
        quantity_entry = ttk.Entry(self.window, width=40)
        quantity_entry.pack(pady=5)
        
        def submit():
            book_name = book_name_entry.get().strip()
            author = author_entry.get().strip()
            category = category_entry.get().strip()
            quantity = quantity_entry.get().strip()

            # -------------------------------------------------
            # Validation
            # -------------------------------------------------

            if not book_name:
                messagebox.showerror(
                    "Validation Error",
                    "Book name cannot be empty.",
                    parent=self.window,
                )

                return

            if not author:
                messagebox.showerror(
                    "Validation Error",
                    "Author details cannot be empty.",
                    parent=self.window,
                )

                return

            if not category:
                messagebox.showerror(
                    "Validation Error", "category cannot be empty.", parent=self.window
                )

                return

            if not quantity:
                messagebox.showerror(
                    "Validation Error",
                    "quantity field cannot be empty.",
                    parent=self.window,
                )

                return
            
            # -------------------------------------------------
            # API Data
            # -------------------------------------------------

            bk_data = {
                    "book_name": book_name,
                    "author": author,
                    "category": category,
                    "quantity": quantity
                }

            # -------------------------------------------------
            # POST API
            # -------------------------------------------------

            try:
                response = requests.post(API_URL, json=bk_data, timeout=5)

                # ---------------------------------------------
                # Success
                # ---------------------------------------------

                if response.status_code in (200, 201):
                    messagebox.showinfo(
                        "Success", "book added successfully.", parent=self.window
                    )

                    # Return to book list
                    self.create_ui()
                    self.load_books()

                    return

                # ---------------------------------------------
                # Validation Error
                # ---------------------------------------------

                if response.status_code == 422:
                    try:
                        error_data = response.json()

                        detail = error_data.get("detail", "Invalid book data.")

                        # Pydantic validation detail is usually
                        # a list of dictionaries.
                        if isinstance(detail, list):
                            messages = []

                            for error in detail:
                                location = error.get("loc", [])

                                message = error.get("msg", "Invalid value.")

                                field = location[-1] if location else "Field"

                                messages.append(f"{field}: {message}")

                            detail = "\n".join(messages)

                    except ValueError:
                        detail = "Invalid book data."

                    messagebox.showerror(
                        "Validation Error", str(detail), parent=self.window
                    )

                    return

                # ---------------------------------------------
                # Other API errors
                # ---------------------------------------------

                try:
                    error_data = response.json()

                    message = error_data.get("detail", "Unable to add book details.")

                except ValueError:
                    message = response.text

                messagebox.showerror(
                    "API Error",
                    f"Status: {response.status_code}\n\n" f"{message}",
                    parent=self.window,
                )

            # -------------------------------------------------
            # Connection Error
            # -------------------------------------------------

            except requests.exceptions.ConnectionError:
                messagebox.showerror(
                    "Connection Error",
                    "Unable to connect to FastAPI.\n\n"
                    "Make sure the server is running at:\n"
                    f"{API_URL}",
                    parent=self.window,
                )

            # -------------------------------------------------
            # Timeout
            # -------------------------------------------------

            except requests.exceptions.Timeout:
                messagebox.showerror(
                    "Timeout",
                    "The FastAPI server took too long to respond.",
                    parent=self.window,
                )

            # -------------------------------------------------
            # Other Request Error
            # -------------------------------------------------

            except requests.exceptions.RequestException as error:
                messagebox.showerror("Request Error", str(error), parent=self.window)

        # =====================================================
        # BUTTONS
        # =====================================================

        ttk.Button(self.window, text="Add book", width=25, command=submit).pack()

        ttk.Button(
            self.window, text="Back", width=25, command=self.show_book_list
        ).pack()
    # =====================================================
    # Update
    # =====================================================

    def update_book(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showinfo(
                "Update Book", "Select a book and update it.", parent=self.window
            )
            return

        # Get values from selected row
        book = self.tree.item(selected_item[0], "values")

        book_id = book[0]
        current_name = book[1]
        current_author = book[2]
        current_category = book[3]
        current_quantity = book[4]
        current_status = book[5]

        self.clear_window()

    # -------------------------------------------------
    # Title
    # -------------------------------------------------

        ttk.Label(self.window, text="Update Book Details", font=("Arial", 22, "bold")).pack(
            pady=20
        )

        ttk.Label(self.window, text="Book Name").pack()
        book_name_entry = ttk.Entry(self.window, width=40)
        book_name_entry.pack(pady=5)
        book_name_entry.insert(0, current_name)

        ttk.Label(self.window, text="Author").pack()
        author_entry = ttk.Entry(self.window, width=40)
        author_entry.pack(pady=5)
        author_entry.insert(0, current_author)

        ttk.Label(self.window, text="Category").pack()
        category_entry = ttk.Entry(self.window, width=40)
        category_entry.pack(pady=5)
        category_entry.insert(0, current_category)

        ttk.Label(self.window, text="Quantity").pack()
        quantity_entry = ttk.Entry(self.window, width=40)
        quantity_entry.pack(pady=5)
        quantity_entry.insert(0, current_quantity)

        ttk.Label(self.window, text="status").pack()
        status_entry = ttk.Entry(self.window, width=40)
        status_entry.pack(pady=5)
        status_entry.insert(0, current_status)

        def submit_update():
            book_name = book_name_entry.get().strip()
            author = author_entry.get().strip()
            category = category_entry.get().strip()
            quantity = quantity_entry.get().strip()
            status = status_entry.get().strip()

            # validation
            if not book_name:
                messagebox.showerror(
                    "Validation Error",
                    "Book name cannot be empty.",
                    parent=self.window,
                )
                return
            if not author:
                messagebox.showerror(
                    "Validation Error",
                    "Book author cannot be empty.",
                    parent=self.window,
                )
                return
            if not category:
                messagebox.showerror(
                    "Validation Error",
                    "category field cannot be empty.",
                    parent=self.window,
                )
                return
            if not quantity:
                messagebox.showerror(
                    "Validation Error",
                    "Quantity cannot be empty.",
                    parent=self.window,
                )
                return
            if not status:
                messagebox.showerror(
                    "Validation Error",
                    "status field cannot be empty.",
                    parent=self.window,
                )
                return

            # Updated book Data
            bk_data = {
                "book_name": book_name,
                "author": author,
                "category": category,
                "quantity": quantity,
            }

            try:
                response = requests.put(f"{API_URL}/{book_id}", json=bk_data, timeout=5)

                # Success
                if response.status_code in (200, 201):
                    messagebox.showinfo(
                        "Success", "Book details updated successfully.", parent=self.window
                    )
                    # Return to book list
                    self.show_book_list()
                    return

                # Validation Error
                if response.status_code == 422:
                    try:
                        error_data = response.json()
                        detail = error_data.get("detail", "Invalid book data.")

                        if isinstance(detail, list):
                            messages = []
                            for error in detail:
                                location = error.get("loc", [])
                                message = error.get("msg", "Invalid value.")
                                field = location[-1] if location else "Field"
                                messages.append(f"{field}: {message}")
                            detail = "\n".join(messages)

                    except ValueError:
                        detail = "Invalid book data."
                    messagebox.showerror(
                        "Validation Error", str(detail), parent=self.window
                    )
                    return

                # Other API Errors
                try:
                    error_data = response.json()
                    message = error_data.get("detail", "Unable to update book details.")
                except ValueError:
                    message = response.text
                messagebox.showerror(
                    "API Error",
                    f"Status: {response.status_code}\n\n" f"{message}",
                    parent=self.window,
                )

            # Connection Error
            except requests.exceptions.ConnectionError:
                messagebox.showerror(
                    "Connection Error",
                    "Unable to connect to FastAPI.\n\n"
                    "Make sure the server is running at:\n"
                    f"{API_URL}",
                    parent=self.window,
                )

            # Timeout
            except requests.exceptions.Timeout:
                messagebox.showerror(
                    "Timeout",
                    "The FastAPI server took too long to respond.",
                    parent=self.window,
                )

            # -------------------------------------------------
            # Other Request Error
            # -------------------------------------------------
            except requests.exceptions.RequestException as error:
                messagebox.showerror("Request Error", str(error), parent=self.window)

        # =================================================
        # BUTTONS
        # =================================================
        ttk.Button(self.window, text="Update Books", width=25, command=submit_update).pack(
            pady=10
        )

        ttk.Button(self.window, text="Back", width=25, command=self.show_book_list).pack(
            pady=5
        )

    # =====================================================
    # Delete
    # =====================================================
    def delete_book(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning(
                "Select Book", "Please select a book.", parent=self.window
            )
            return
        values = self.tree.item(selected[0])["values"]
        book_id = values[0]

        confirm = messagebox.askyesno(
            "Confirm Delete", "Delete selected book?", parent=self.window
        )

        if not confirm:
            return

        try:
            response = requests.delete(f"{API_URL}/{book_id}", timeout=5)

            response.raise_for_status()
            messagebox.showinfo(
                "Success", "Book deleted successfully.", parent=self.window
            )

            self.load_books()

        except requests.RequestException as error:
            messagebox.showerror("API Error", str(error), parent=self.window)

    def show_book_list(self):
        self.clear_window()
        self.create_ui()
        self.load_books()

    def clear_window(self):
        for widget in self.window.winfo_children():
            widget.destroy()
