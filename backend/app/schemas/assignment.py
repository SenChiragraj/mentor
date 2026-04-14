from pydantic import BaseModel

class AssignmentCreate(BaseModel):
    studentId: str
    courseId: str