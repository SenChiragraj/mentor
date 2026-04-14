import numpy as np
from sqlalchemy import select
from app.models import Question
from app.services.embedding import get_embedding

def cosine(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


async def retrieve(db, concept, difficulty):

    stmt = select(Question).where(
        Question.concept == concept,
        Question.difficulty == difficulty
    )

    res = await db.execute(stmt)
    questions = res.scalars().all()

    query_emb = get_embedding(concept)

    scored = []

    for q in questions:
        sim = cosine(query_emb, q.embedding)
        scored.append((sim, q))

    scored.sort(reverse=True, key=lambda x: x[0])

    return [q for _, q in scored[:3]]