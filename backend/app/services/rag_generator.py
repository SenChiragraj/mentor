import json
from app.services.retrieval import retrieve
from app.services.llm import llm

async def generate_question(concept, difficulty):

    examples = await retrieve(concept, difficulty, concept)

    context = "\n\n".join([
        f"{q['title']} - {q['description']}"
        for q in examples
    ])

    prompt = f"""
Generate a new question.

Concept: {concept}
Difficulty: {difficulty}

Examples:
{context}

Return STRICT JSON:
{{
"title": "...",
"description": "...",
"options": ["A","B","C","D"],
"answer": "A",
"concept": "{concept}",
"difficulty": "{difficulty}",
"marks": 5
}}
"""

    res = await llm.ainvoke(prompt)

    try:
        return json.loads(res.content)
    except:
        return None