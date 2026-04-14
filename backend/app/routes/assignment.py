from fastapi import APIRouter, Depends
from app.models import Assignment
from app.db import SessionLocal

router = APIRouter()

async def get_db():
    async with SessionLocal() as db:
        yield db


@router.post("/")
async def assign(data: dict, db=Depends(get_db)):

    obj = Assignment(
        studentId=data["studentId"],
        courseId=data["courseId"],
        status="assigned"
    )

    db.add(obj)
    await db.commit()

    return {"status": "assigned"}

@router.get("/student/{studentId}")
async def get_student_courses(studentId: str, db=Depends(get_db)):

    assignments = []
    async for a in db.assignments.find({"studentId": studentId}):
        a["id"] = str(a["_id"])
        assignments.append(a)

    return assignments