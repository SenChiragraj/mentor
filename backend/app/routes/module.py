from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db import SessionLocal
from app.models import Module
from app.schemas.module import ModuleCreate

router = APIRouter()


# DB Dependency
async def get_db():
    async with SessionLocal() as db:
        yield db


# CREATE MODULE
@router.post("/")
async def create_module(
    module: ModuleCreate,
    db: AsyncSession = Depends(get_db)
):
    new_module = Module(
        name=module.name,
        courseId=module.courseId
    )

    db.add(new_module)
    await db.commit()
    await db.refresh(new_module)

    return {"id": new_module.id}


# GET MODULES BY COURSE
@router.get("/course/{courseId}")
async def get_modules(
    courseId: str,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Module).where(Module.courseId == courseId)
    )

    modules = result.scalars().all()

    return [
        {
            "id": m.id,
            "name": m.name,
            "courseId": m.courseId
        }
        for m in modules
    ]