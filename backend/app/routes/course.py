from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db import SessionLocal
from app.models import Course
from app.schemas.course import CourseCreate

router = APIRouter()


# DB Dependency
async def get_db():
    async with SessionLocal() as db:
        yield db


# CREATE COURSE
@router.post("/")
async def create_course(
    course: CourseCreate,
    db: AsyncSession = Depends(get_db)
):
    new_course = Course(
        name=course.name,
        description=course.description
    )

    db.add(new_course)
    await db.commit()
    await db.refresh(new_course)

    return {"id": new_course.id}


# GET ALL COURSES
@router.get("/")
async def get_courses(db: AsyncSession = Depends(get_db)):

    result = await db.execute(select(Course))
    courses = result.scalars().all()

    return [
        {
            "id": c.id,
            "name": c.name,
            "description": c.description
        }
        for c in courses
    ]