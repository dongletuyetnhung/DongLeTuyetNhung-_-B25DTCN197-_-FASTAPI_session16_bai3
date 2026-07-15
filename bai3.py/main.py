from fastapi import FastAPI
from database import Base, engine
from schemas import EnrollmentCreate, EnrollmentResponse, StudentCourseResponse

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.post(
    "/enrollments",
    response_model=EnrollmentResponse,
    status_code=201
)
def create_enrollment(data: EnrollmentCreate):
    pass


@app.get(
    "/students/{student_id}/courses",
    response_model=StudentCourseResponse
)
def get_student_courses(student_id: int):
    pass