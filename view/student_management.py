import tkinter as tk
from tkinter import ttk, messagebox

import requests


API_URL = "http://127.0.0.1:8000/students"


class StudentManagement:

    def __init__(self, parent):

        self.window = tk.Toplevel(
            parent
        )

        self.window.title(
            "Student Management"
        )

        self.window.geometry(
            "900x550"
        )

        self.create_ui()

        self.load_students()

    def create_ui(self):

        ttk.Label(
            self.window,
            text="Student Management",
            font=("Arial", 20, "bold")
        ).pack(pady=15)

        ttk.Label(
            self.window,
            text="Search Student"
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

        columns = (
            "student_id",
            "student_name",
            "class",
            "email",
            "mobile"
        )

        self.tree = ttk.Treeview(
            self.window,
            columns=columns,
            show="headings"
        )

        headings = {
            "student_id": "ID",
            "student_name": "Name",
            "class": "Class",
            "email": "Email",
            "mobile": "Mobile"
        }

        for column in columns:

            self.tree.heading(
                column,
                text=headings[column]
            )

        self.tree.pack(
            fill=tk.BOTH,
            expand=True,
            padx=10,
            pady=10
        )

        ttk.Button(
            self.window,
            text="Add Student",
            command=self.add_student
        ).pack(pady=10)

    def load_students(self):

        try:

            response = requests.get(
                API_URL + "/",
                timeout=5
            )

            response.raise_for_status()

            self.students = response.json()

            self.display_students(
                self.students
            )

        except requests.RequestException as error:

            messagebox.showerror(
                "API Error",
                str(error),
                parent=self.window
            )

    def display_students(
        self,
        students
    ):

        for item in self.tree.get_children():

            self.tree.delete(item)

        for student in students:

            self.tree.insert(
                "",
                tk.END,
                values=(
                    student["student_id"],
                    student["student_name"],
                    student["class"],
                    student["email"],
                    student["mobile"]
                )
            )

    def live_search(
        self,
        event=None
    ):

        text = (
            self.search_entry
            .get()
            .lower()
            .strip()
        )

        if not text:

            self.display_students(
                self.students
            )

            return

        matched = list(
            filter(
                lambda student:
                    text in
                    student["student_name"].lower()
                or
                    text in
                    student["class"].lower()
                or
                    text in
                    student["email"].lower(),
                self.students
            )
        )

        self.display_students(
            matched
        )

    def add_student(self):

        messagebox.showinfo(
            "Add Student",
            "Student form will be implemented here.",
            parent=self.window
        )