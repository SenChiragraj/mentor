from pydantic import BaseModel

class ModuleCreate(BaseModel):
    name: str
    courseId: str