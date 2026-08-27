import json
import re
from pathlib import Path
from functools import wraps


def handle_errors(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        try:
            return func(*args, **kwargs)

        except FileNotFoundError:
            raise Exception("students.json file not found.")

        except json.JSONDecodeError:
            raise Exception(
                "students.json contains invalid JSON."
            )

        except Exception as error:
            raise Exception(str(error))

    return wrapper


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


class ManageStudent:

    def __init__(self):

        self.file_path = (
            Path(__file__).resolve().parents[1]
            / "data"
            / "students.json"
        )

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

    @handle_errors
    def save_students(self, students):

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

    @staticmethod
    def validate_name(name):

        name = name.strip()

        if not re.fullmatch(
            r"[A-Za-z][A-Za-z .'-]*",
            name
        ):

            raise ValueError(
                "Invalid student name."
            )

        return name

    @staticmethod
    def validate_mobile(mobile):

        mobile = mobile.strip()

        if not re.fullmatch(
            r"\d{10}",
            mobile
        ):

            raise ValueError(
                "Mobile number must contain 10 digits."
            )

        return mobile

    @staticmethod
    def validate_email(email):

        email = email.strip()

        if not re.fullmatch(
            r"^[\w.-]+@[\w.-]+\.[A-Za-z]{2,}$",
            email
        ):

            raise ValueError(
                "Invalid email address."
            )

        return email

    @staticmethod
    def generate_id(students):

        ids = (
            int(student["student_id"])
            for student in students
            if str(student["student_id"]).isdigit()
        )

        return max(ids, default=200000) + 1

    @handle_errors
    def add_student(
        self,
        student_name,
        student_class,
        email,
        mobile
    ):

        student_name = self.validate_name(
            student_name
        )

        email = self.validate_email(
            email
        )

        mobile = self.validate_mobile(
            mobile
        )

        students = self.load_students()

        student_id = self.generate_id(
            students
        )

        student = Student(
            student_id,
            student_name,
            student_class,
            email,
            mobile
        )

        students.append(
            student.to_dict()
        )

        self.save_students(
            students
        )

        return True