from pydantic import BaseModel
from datetime import datetime


class CourseResponse(BaseModel):
    id: int
    name: str

    model_config = {
        "from_attributes": True
    }


class StudentCourseResponse(BaseModel):
    student_id: int
    full_name: str
    courses: list[CourseResponse]

    model_config = {
        "from_attributes": True
    }


class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int


class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    enrolled_at: datetime

    model_config = {
        "from_attributes": True
    }