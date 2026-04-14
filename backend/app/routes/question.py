from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db import SessionLocal
from app.models import Question
from app.services.embedding import get_embedding
from app.services.rag_generator import generate_question
from app.services.validator import validate_question
from app.utils.constant import VALID_CONCEPTS, VALID_DIFFICULTY

router = APIRouter()


# DB Dependency
async def get_db():
    async with SessionLocal() as db:
        yield db


# CREATE QUESTION
@router.post("/")
async def create_question(
    data: dict,
    db: AsyncSession = Depends(get_db)
):

    # Validate concept
    if data["concept"] not in VALID_CONCEPTS:
        return {"error": "Invalid concept"}

    # Validate difficulty
    if data["difficulty"] not in VALID_DIFFICULTY:
        return {"error": "Invalid difficulty"}

    # Validate structure
    if not validate_question(data):
        return {"error": "Invalid question"}

    # Dedup check
    result = await db.execute(
        select(Question).where(Question.title == data["title"])
    )
    existing = result.scalar()

    if existing:
        return {"error": "Duplicate question"}

    # Create question
    q = Question(
        **data,
        embedding=get_embedding(data["title"] + data["description"])
    )

    db.add(q)
    await db.commit()
    await db.refresh(q)

    return {"id": q.id}


# GET QUESTIONS BY MODULE (FIXED)
@router.get("/module/{moduleId}")
async def get_questions(
    moduleId: str,
    db: AsyncSession = Depends(get_db)
):

    result = await db.execute(
        select(Question).where(Question.moduleId == moduleId)
    )

    questions = result.scalars().all()

    return [
        {
            "id": q.id,
            "title": q.title,
            "description": q.description,
            "options": q.options,
            "concept": q.concept,
            "difficulty": q.difficulty
        }
        for q in questions
    ]


# RAG GENERATION (FIXED)
@router.post("/rag-generate")
async def rag_generate(
    data: dict,
    db: AsyncSession = Depends(get_db)
):

    if data["concept"] not in VALID_CONCEPTS:
        return {"error": "Invalid concept"}

    if data["difficulty"] not in VALID_DIFFICULTY:
        return {"error": "Invalid difficulty"}

    result = await generate_question(
        db,
        data["concept"],
        data["difficulty"]
    )

    if not result:
        return {"error": "Generation failed"}

    return result