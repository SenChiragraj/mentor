from pydantic import BaseModel
from typing import List

class QuestionCreate(BaseModel):
    moduleId: str
    title: str
    description: str
    options: List[str]
    answer: str
    concept: str
    difficulty: str
    marks: int