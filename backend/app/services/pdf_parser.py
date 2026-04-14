from pypdf import PdfReader
import io


def extract_questions(file_bytes):

    reader = PdfReader(io.BytesIO(file_bytes))
    text = ""

    for page in reader.pages:
        text += page.extract_text() + "\n"

    # VERY SIMPLE PARSER (you will improve later)
    blocks = text.split("\n\n")

    questions = []

    for b in blocks:

        if "A." in b and "B." in b:
            try:
                lines = b.split("\n")

                title = lines[0]

                options = [l for l in lines if l.startswith(("A.", "B.", "C.", "D."))]

                answer = options[0] if options else ""

                questions.append({
                    "moduleId": "default",
                    "title": title,
                    "description": b,
                    "options": options,
                    "answer": answer,
                    "concept": "Arrays",  # TEMP (fix later)
                    "difficulty": "Medium",
                    "marks": 5
                })

            except:
                continue

    return questions