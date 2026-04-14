import json
from app.services.retrieval import retrieve
from app.services.llm import llm

async def generate_question(db, concept, difficulty):

    examples = await retrieve(db, concept, difficulty)

    context = "\n\n".join([
        f"{q.title} - {q.description}" for q in examples
    ])

    prompt = f"""
Generate a question.

Concept: {concept}
Difficulty: {difficulty}

Examples:
{context}

Return JSON:
{{
"title":"...",
"description":"...",
"options":["A","B","C","D"],
"answer":"A",
"concept":"{concept}",
"difficulty":"{difficulty}",
"marks":5
}}
"""

    res = await llm.ainvoke(prompt)

    try:
        return json.loads(res.content)
    except:
        return None