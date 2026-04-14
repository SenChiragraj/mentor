from langchain.prompts import PromptTemplate

question_prompt = PromptTemplate(
    input_variables=["concept", "difficulty", "examples"],
    template="""
You are an expert problem setter.

Generate ONE high-quality question.

Constraints:
- Concept: {concept}
- Difficulty: {difficulty}
- Follow style similar to examples

Examples:
{examples}

Output STRICT JSON:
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
)