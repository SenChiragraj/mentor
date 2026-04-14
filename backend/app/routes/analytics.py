from fastapi import APIRouter, Depends
from sqlalchemy import select
from collections import defaultdict
from app.models import Attempt
from app.db import SessionLocal

router = APIRouter()

async def get_db():
    async with SessionLocal() as db:
        yield db


@router.get("/student/{studentId}")
async def analytics(studentId: str, db=Depends(get_db)):

    stmt = select(Attempt).where(Attempt.studentId == studentId)
    res = await db.execute(stmt)

    attempts = res.scalars().all()

    correct = defaultdict(int)
    total = defaultdict(int)

    for a in attempts:
        for ans in a.answers:
            total[ans["concept"]] += 1
            if ans["correct"]:
                correct[ans["concept"]] += 1

    return [
        {"concept": c, "accuracy": (correct[c]/total[c])*100}
        for c in total
    ]