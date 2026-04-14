from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import SessionLocal
from app.services.pdf_parser import extract_questions
from app.services.embedding import get_embedding
from app.services.validator import validate_question
from app.models import Question

router = APIRouter()


async def get_db():
    async with SessionLocal() as db:
        yield db


@router.post("/pdf")
async def upload_pdf(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db)
):

    content = await file.read()

    questions = extract_questions(content)

    saved = 0

    for q in questions:

        if not validate_question(q):
            continue

        q["embedding"] = get_embedding(q["title"] + q["description"])

        new_q = Question(**q)

        db.add(new_q)
        saved += 1

    await db.commit()

    return {
        "total_extracted": len(questions),
        "saved": saved
    }