import json
import re
from pathlib import Path
from functools import wraps

# ERROR HANDLER
def handle_errors(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except FileNotFoundError:

            raise Exception(
                "students.json file not found."
            )

        except json.JSONDecodeError:

            raise Exception(
                "students.json contains invalid JSON."
            )

        except Exception as error:

            raise Exception(str(error))

    return wrapper


# =====================================================
# STUDENT MODEL
# =====================================================

class Student:

    def __init__(
        self,
        student_id,
        student_name,
        student_class,
        email,
        mobile
    ):

        self.student_id = student_id
        self.student_name = student_name
        self.student_class = student_class
        self.email = email
        self.mobile = mobile

    def to_dict(self):

        return {
            "student_id": self.student_id,
            "student_name": self.student_name,
            "class": self.student_class,
            "email": self.email,
            "mobile": self.mobile
        }


# =====================================================
# MANAGE STUDENT
# =====================================================

class ManageStudent:

    def __init__(self):

        self.file_path = (
            Path(__file__).resolve().parents[1]
            / "data"
            / "students.json"
        )

    # =================================================
    # LOAD STUDENTS
    # =================================================

    @handle_errors
    def load_students(self):

        if not self.file_path.exists():

            self.save_students([])

        with open(
            self.file_path,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    # =================================================
    # SAVE STUDENTS
    # =================================================

    @handle_errors
    def save_students(self, students):

        self.file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            self.file_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                students,
                file,
                indent=4
            )

    # =================================================
    # VALIDATE NAME
    # =================================================

    @staticmethod
    def validate_name(name):

        name = name.strip()

        if not name:

            raise ValueError(
                "Student name cannot be empty."
            )

        if not re.fullmatch(
            r"[A-Za-z][A-Za-z .'-]*",
            name
        ):

            raise ValueError(
                "Invalid student name."
            )

        return name

    # =================================================
    # VALIDATE CLASS
    # =================================================

    @staticmethod
    def validate_class(student_class):

        student_class = student_class.strip()

        if not student_class:

            raise ValueError(
                "Class cannot be empty."
            )

        return student_class

    # =================================================
    # VALIDATE MOBILE
    # =================================================

    @staticmethod
    def validate_mobile(mobile):

        mobile = mobile.strip()

        if not re.fullmatch(
            r"\d{10}",
            mobile
        ):

            raise ValueError(
                "Mobile number must contain exactly 10 digits."
            )

        return mobile

    # =================================================
    # VALIDATE EMAIL
    # =================================================

    @staticmethod
    def validate_email(email):

        email = email.strip()

        if not re.fullmatch(
            r"^[\w\.-]+@[\w\.-]+\.[A-Za-z]{2,}$",
            email
        ):

            raise ValueError(
                "Invalid email address."
            )

        return email

    # =================================================
    # GENERATE STUDENT ID
    # =================================================

    @staticmethod
    def generate_id(students):

        ids = (
            int(student["student_id"])
            for student in students
            if str(
                student.get("student_id", "")
            ).isdigit()
        )

        return max(
            ids,
            default=200000
        ) + 1

    # =================================================
    # ADD STUDENT
    # =================================================

    @handle_errors
    def add_student(
        self,
        student_name,
        student_class,
        email,
        mobile
    ):

        # ---------------------------------------------
        # Validate
        # ---------------------------------------------

        student_name = self.validate_name(
            student_name
        )

        student_class = self.validate_class(
            student_class
        )

        email = self.validate_email(
            email
        )

        mobile = self.validate_mobile(
            mobile
        )

        # ---------------------------------------------
        # Load existing students
        # ---------------------------------------------

        students = self.load_students()

        # ---------------------------------------------
        # Generate unique ID
        # ---------------------------------------------

        student_id = self.generate_id(
            students
        )

        # ---------------------------------------------
        # Create Student
        # ---------------------------------------------

        student = Student(
            student_id,
            student_name,
            student_class,
            email,
            mobile
        )

        # ---------------------------------------------
        # Save
        # ---------------------------------------------

        students.append(
            student.to_dict()
        )

        self.save_students(
            students
        )

        return student.to_dict()
    
    @handle_errors
    def update_student(
        self,
        student_id,
        student_name,
        student_class,
        email,
        mobile):
        students = self.load_students()
        
        for student in students:
            if student["student_id"] == student_id:
                student["student_name"] = (self.validate_name(student_name))
                student["student_class"] = (self.validate_class(student_class))
                student["email"] = (self.validate_email(email))
                student["mobile"] = (self.validate_mobile(mobile))
                
                self.save_students(students)
                return True
            
        return False
    
    @handle_errors    
    def delete_student(self, student_id):
            students = self.load_students()

            updated_student = list(
                filter(
                    lambda data:
                        data["student_id"] != student_id,
                    students
                )
            )

            if len(updated_student) == len(students):
                return False

            self.save_students(updated_student)
            return True
