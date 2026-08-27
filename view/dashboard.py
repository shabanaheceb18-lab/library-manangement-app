import tkinter as tk
from tkinter import ttk
from view.issues_management import IssueManagementApp
from model.book import ManageBook
from model.student import ManageStudent
from model.issue import IssueManager

class Dashboard:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Library Management System"
        )

        self.root.geometry(
            "700x500"
        )
        self.bookDB = ManageBook()

        self.studentDB = ManageStudent()

        self.issueDB = IssueManager(
        self.bookDB,
        self.studentDB
    )
        self.create_dashboard()

    def clear_window(self):

        for widget in self.root.winfo_children():

            widget.destroy()

    def create_dashboard(self):

        self.clear_window()

        ttk.Label(
            self.root,
            text="Library Management System",
            font=("Arial", 24, "bold")
        ).pack(pady=40)

        ttk.Button(
            self.root,
            text="Book Management",
            width=30,
            command=self.open_books
        ).pack(pady=10)

        ttk.Button(
            self.root,
            text="Student Management",
            width=30,
            command=self.open_students
        ).pack(pady=10)

        ttk.Button(
            self.root,
            text="Issue / Return",
            width=30,
            command=self.open_issue_management
        ).pack(pady=10)

        ttk.Button(
            self.root,
            text="Exit",
            width=30,
            command=self.root.destroy
        ).pack(pady=10)

    def open_books(self):

        from view.book_management import BookManagement

        BookManagement(
            self.root
        )

    def open_students(self):

        from view.student_management import StudentManagement

        StudentManagement(
            self.root
        )
    def open_issue_management(self):
        print("ISSUE BUTTON CLICKED")
        try:
            IssueManagementApp(
                self.root,
                self.issueDB,
                self.bookDB,
                self.studentDB
            )

        except Exception as error:

            messagebox.showerror(
                "Issue Management Error",
                str(error),
                parent=self.root
            )