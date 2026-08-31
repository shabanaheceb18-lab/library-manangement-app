import tkinter as tk
from tkinter import ttk, messagebox

import requests

API_URL = "http://127.0.0.1:8000/students"


class StudentManagement:
    def __init__(self, parent):
        self.window = tk.Toplevel(parent)
        self.window.title("Student Management")
        self.window.geometry("900x550")
        self.students = []
        self.create_ui()
        self.load_students()

    # Clear Window
    def clear_window(self):
        for widget in self.window.winfo_children():
            widget.destroy()

    # STUDENT LIST UI
    def create_ui(self):
        ttk.Label(
            self.window, text="Student Management", font=("Arial", 20, "bold")
        ).pack(pady=15)

        ttk.Label(self.window, text="Search Student").pack()
        self.search_entry = ttk.Entry(self.window, width=50)
        self.search_entry.pack(pady=5)
        self.search_entry.bind("<KeyRelease>", self.live_search)
        columns = ("student_id", "student_name", "class", "email", "mobile")
        self.tree = ttk.Treeview(self.window, columns=columns, show="headings")

        headings = {
            "student_id": "ID",
            "student_name": "Name",
            "class": "Class",
            "email": "Email",
            "mobile": "Mobile",
        }

        for column in columns:

            self.tree.heading(column, text=headings[column])

            self.tree.column(column, width=150)

        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        button_frame = ttk.Frame(self.window)
        button_frame.pack(pady=10)
        ttk.Button(self.window, text="Add Student", command=self.add_student).pack(
            padx=10, side="left", expand=True, fill="x"
        )

        ttk.Button(
            self.window, text="update Student", command=self.update_student
        ).pack(padx=10, side="left", expand=True, fill="x")

        ttk.Button(
            self.window, text="Delete Student", command=self.delete_student
        ).pack(padx=10, side="left", expand=True, fill="x")

    def load_students(self):
        try:
            response = requests.get(API_URL, timeout=5)
            response.raise_for_status()
            self.students = response.json()
            self.display_students(self.students)

        except requests.exceptions.ConnectionError:
            messagebox.showerror(
                "Connection Error",
                "Unable to connect to FastAPI.\n\n"
                "Make sure the server is running at:\n"
                f"{API_URL}",
                parent=self.window,
            )

        except requests.exceptions.Timeout:
            messagebox.showerror(
                "Timeout",
                "The FastAPI server took too long to respond.",
                parent=self.window,
            )

        except requests.exceptions.RequestException as error:
            messagebox.showerror("API Error", str(error), parent=self.window)
        except ValueError:

            messagebox.showerror(
                "API Error", "FastAPI returned invalid JSON.", parent=self.window
            )

    # =====================================================
    # DISPLAY STUDENTS
    # =====================================================

    def display_students(self, students):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for student in students:
            self.tree.insert(
                "",
                tk.END,
                values=(
                    student.get("student_id", ""),
                    student.get("student_name", ""),
                    student.get("class", ""),
                    student.get("email", ""),
                    student.get("mobile", ""),
                ),
            )

    # =====================================================
    # LIVE SEARCH
    # =====================================================

    def live_search(self, event=None):
        text = self.search_entry.get().lower().strip()

        if not text:
            self.display_students(self.students)
            return

        matched = list(
            filter(
                lambda student: text in str(student.get("student_name", "")).lower()
                or text in str(student.get("class", "")).lower()
                or text in str(student.get("email", "")).lower()
                or text in str(student.get("student_id", "")).lower()
                or text in str(student.get("mobile", "")).lower(),
                self.students,
            )
        )

        self.display_students(matched)

    # =====================================================
    # ADD STUDENT UI
    # =====================================================

    def add_student(self):
        self.clear_window()
        ttk.Label(
            self.window, text="Add Student Details", font=("Arial", 22, "bold")
        ).pack(pady=20)

        # -------------------------------------------------
        # Student Name
        # -------------------------------------------------

        ttk.Label(self.window, text="Student Name").pack()

        student_name_entry = ttk.Entry(self.window, width=40)

        student_name_entry.pack(pady=5)

        # -------------------------------------------------
        # Class
        # -------------------------------------------------

        ttk.Label(self.window, text="Class").pack()

        class_entry = ttk.Entry(self.window, width=40)

        class_entry.pack(pady=5)

        # -------------------------------------------------
        # Email
        # -------------------------------------------------

        ttk.Label(self.window, text="Email").pack()

        email_entry = ttk.Entry(self.window, width=40)

        email_entry.pack(pady=5)

        # -------------------------------------------------
        # Mobile
        # -------------------------------------------------

        ttk.Label(self.window, text="Mobile Number").pack()

        mobile_entry = ttk.Entry(self.window, width=40)

        mobile_entry.pack(pady=5)

        # =================================================
        # SUBMIT FUNCTION
        # =================================================

        def submit():
            student_name = student_name_entry.get().strip()
            class_details = class_entry.get().strip()
            email_id = email_entry.get().strip()
            mobile_number = mobile_entry.get().strip()

            # -------------------------------------------------
            # Validation
            # -------------------------------------------------

            if not student_name:
                messagebox.showerror(
                    "Validation Error",
                    "Student name cannot be empty.",
                    parent=self.window,
                )

                return

            if not class_details:
                messagebox.showerror(
                    "Validation Error",
                    "Class details cannot be empty.",
                    parent=self.window,
                )

                return

            if not email_id:
                messagebox.showerror(
                    "Validation Error", "Email ID cannot be empty.", parent=self.window
                )

                return

            if not mobile_number:
                messagebox.showerror(
                    "Validation Error",
                    "Mobile number cannot be empty.",
                    parent=self.window,
                )

                return

            # -------------------------------------------------
            # API Data
            # -------------------------------------------------

            student_data = {
                "student_name": student_name,
                "student_class": class_details,
                "email": email_id,
                "mobile": mobile_number,
            }

            # -------------------------------------------------
            # POST API
            # -------------------------------------------------

            try:
                response = requests.post(API_URL, json=student_data, timeout=5)

                # ---------------------------------------------
                # Success
                # ---------------------------------------------

                if response.status_code in (200, 201):
                    messagebox.showinfo(
                        "Success", "Student added successfully.", parent=self.window
                    )

                    # Return to student list
                    self.create_ui()
                    self.load_students()

                    return

                # ---------------------------------------------
                # Validation Error
                # ---------------------------------------------

                if response.status_code == 422:
                    try:
                        error_data = response.json()

                        detail = error_data.get("detail", "Invalid student data.")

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
                        detail = "Invalid student data."

                    messagebox.showerror(
                        "Validation Error", str(detail), parent=self.window
                    )

                    return

                # ---------------------------------------------
                # Other API errors
                # ---------------------------------------------

                try:
                    error_data = response.json()

                    message = error_data.get("detail", "Unable to add student.")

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

        ttk.Button(self.window, text="Add Student", width=25, command=submit).pack()

        ttk.Button(
            self.window, text="Back", width=25, command=self.show_student_list
        ).pack()

    # UPDATE STUDENT

    def update_student(self):

        # -------------------------------------------------
        # Get selected student from Treeview
        # -------------------------------------------------

        selected_item = self.tree.selection()

        if not selected_item:
            messagebox.showwarning(
                "Select Student",
                "Please select a student to update.",
                parent=self.window,
            )
            return

        # Get values from selected row
        student = self.tree.item(selected_item[0], "values")

        student_id = student[0]
        current_name = student[1]
        current_class = student[2]
        current_email = student[3]
        current_mobile = student[4]

        # -------------------------------------------------
        # Clear current screen
        # -------------------------------------------------

        self.clear_window()

        # -------------------------------------------------
        # Title
        # -------------------------------------------------

        ttk.Label(
            self.window, text="Update Student Details", font=("Arial", 22, "bold")
        ).pack(pady=20)

        # -------------------------------------------------
        # Student Name
        # -------------------------------------------------

        ttk.Label(self.window, text="Student Name").pack()

        student_name_entry = ttk.Entry(self.window, width=40)

        student_name_entry.pack(pady=5)

        student_name_entry.insert(0, current_name)

        # -------------------------------------------------
        # Class
        # -------------------------------------------------

        ttk.Label(self.window, text="Class").pack()

        class_entry = ttk.Entry(self.window, width=40)

        class_entry.pack(pady=5)

        class_entry.insert(0, current_class)

        # -------------------------------------------------
        # Email
        # -------------------------------------------------

        ttk.Label(self.window, text="Email").pack()

        email_entry = ttk.Entry(self.window, width=40)

        email_entry.pack(pady=5)

        email_entry.insert(0, current_email)

        # -------------------------------------------------
        # Mobile
        # -------------------------------------------------

        ttk.Label(self.window, text="Mobile Number").pack()

        mobile_entry = ttk.Entry(self.window, width=40)

        mobile_entry.pack(pady=5)

        mobile_entry.insert(0, current_mobile)

        # =================================================
        # UPDATE FUNCTION
        # =================================================

        def submit_update():

            student_name = student_name_entry.get().strip()

            class_details = class_entry.get().strip()

            email_id = email_entry.get().strip()

            mobile_number = mobile_entry.get().strip()

            # -------------------------------------------------
            # Validation
            # -------------------------------------------------

            if not student_name:

                messagebox.showerror(
                    "Validation Error",
                    "Student name cannot be empty.",
                    parent=self.window,
                )

                return

            if not class_details:

                messagebox.showerror(
                    "Validation Error",
                    "Class details cannot be empty.",
                    parent=self.window,
                )

                return

            if not email_id:

                messagebox.showerror(
                    "Validation Error", "Email ID cannot be empty.", parent=self.window
                )

                return

            if not mobile_number:

                messagebox.showerror(
                    "Validation Error",
                    "Mobile number cannot be empty.",
                    parent=self.window,
                )

                return

            # -------------------------------------------------
            # Updated Student Data
            # -------------------------------------------------

            student_data = {
                "student_name": student_name,
                "student_class": class_details,
                "email": email_id,
                "mobile": mobile_number,
            }

            # -------------------------------------------------
            # PUT API
            # -------------------------------------------------

            try:

                response = requests.put(
                    f"{API_URL}/{student_id}", json=student_data, timeout=5
                )

                # -------------------------------------------------
                # Success
                # -------------------------------------------------

                if response.status_code in (200, 201):

                    messagebox.showinfo(
                        "Success", "Student updated successfully.", parent=self.window
                    )

                    # Return to student list
                    self.show_student_list()

                    return

                # -------------------------------------------------
                # Validation Error
                # -------------------------------------------------

                if response.status_code == 422:

                    try:

                        error_data = response.json()

                        detail = error_data.get("detail", "Invalid student data.")

                        if isinstance(detail, list):

                            messages = []

                            for error in detail:

                                location = error.get("loc", [])

                                message = error.get("msg", "Invalid value.")

                                field = location[-1] if location else "Field"

                                messages.append(f"{field}: {message}")

                            detail = "\n".join(messages)

                    except ValueError:

                        detail = "Invalid student data."

                    messagebox.showerror(
                        "Validation Error", str(detail), parent=self.window
                    )

                    return

                # -------------------------------------------------
                # Other API Errors
                # -------------------------------------------------

                try:

                    error_data = response.json()

                    message = error_data.get("detail", "Unable to update student.")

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

        # =================================================
        # BUTTONS
        # =================================================

        ttk.Button(
            self.window, text="Update Student", width=25, command=submit_update
        ).pack(pady=10)

        ttk.Button(
            self.window, text="Back", width=25, command=self.show_student_list
        ).pack(pady=5)

    def delete_student(self):
        selected_item = self.tree.selection()

        if not selected_item:
            messagebox.showwarning(
                "Select Student",
                "Please select a student to delete.",
                parent=self.window,
            )
            return

        # Get values from selected row
        student = self.tree.item(selected_item[0], "values")

        student_id = int(student[0])

        confirm = messagebox.askyesno(
            "Confirm Delete", "Delete selected student record?", parent=self.window
        )

        if not confirm:

            return

        try:
            response = requests.delete(f"{API_URL}/{student_id}", timeout=5)

            response.raise_for_status()

            messagebox.showinfo(
                "Success", "student record deleted successfully.", parent=self.window
            )

            self.load_students()

        except requests.RequestException as error:
            messagebox.showerror("API Error", str(error), parent=self.window)

    # =====================================================
    # BACK TO STUDENT LIST
    # =====================================================

    def show_student_list(self):
        self.clear_window()
        self.create_ui()
        self.load_students()
