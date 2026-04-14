from fastapi import APIRouter, Depends
from sqlalchemy import select, func
from app.models import Question
from app.db import SessionLocal

router = APIRouter()

BLUEPRINT = {
    "Arrays": ["Easy", "Medium"],
    "DP": ["Easy", "Medium"]
}

async def get_db():
    async with SessionLocal() as db:
        yield db


@router.get("/generate")
async def generate_test(db=Depends(get_db)):

    questions = []

    for c in BLUEPRINT:
        for d in BLUEPRINT[c]:

            stmt = select(Question).where(
                Question.concept == c,
                Question.difficulty == d
            ).order_by(func.random()).limit(1)

            res = await db.execute(stmt)
            q = res.scalar()

            if q:
                questions.append(q)

    return {"questions": [q.__dict__ for q in questions]}

from collections import defaultdict

@router.post("/submit")
async def submit_diagnostic(data: dict, db=Depends(get_db)):

    answers = data["answers"]

    concept_correct = defaultdict(int)
    concept_total = defaultdict(int)

    for ans in answers:

        q = await db.questions.find_one({"_id": ans["questionId"]})
        if not q:
            continue

        concept = q["concept"]
        concept_total[concept] += 1

        if ans["selected"] == q["answer"]:
            concept_correct[concept] += 1

    # build profile
    profile = {}

    for concept in concept_total:
        total = concept_total[concept]
        correct = concept_correct[concept]

        accuracy = correct / total

        if accuracy > 0.75:
            level = "Strong"
        elif accuracy > 0.4:
            level = "Medium"
        else:
            level = "Weak"

        profile[concept] = level

    # store profile
    await db.student_profiles.update_one(
        {"studentId": data["studentId"]},
        {"$set": {"profile": profile}},
        upsert=True
    )

    return {"profile": profile}