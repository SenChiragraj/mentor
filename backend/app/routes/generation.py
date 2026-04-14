from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import SessionLocal
from app.services.rag_generator import generate_question

router = APIRouter()

async def get_db():
    async with SessionLocal() as db:
        yield db


@router.post("/generate")
async def generate(data: dict, db: AsyncSession = Depends(get_db)):

    q = await generate_question(db, data["concept"], data["difficulty"])

    return q or {"error": "failed"}