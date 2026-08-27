from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr, Field

from model.student import ManageStudent


router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

student_db = ManageStudent()


class StudentRequest(BaseModel):

    student_name: str = Field(
        min_length=1
    )

    student_class: str = Field(
        min_length=1
    )

    email: EmailStr

    mobile: str = Field(
        min_length=10,
        max_length=10
    )


# =====================================================
# GET /students
# =====================================================

@router.get("/")
def get_students():

    return student_db.load_students()


# =====================================================
# POST /students
# =====================================================

@router.post("/")
def create_student(
    student: StudentRequest
):

    result = student_db.add_student(
        student.student_name,
        student.student_class,
        str(student.email),
        student.mobile
    )

    if not result:

        raise HTTPException(
            status_code=400,
            detail="Unable to add student."
        )

    return {
        "message": "Student added successfully."
    }