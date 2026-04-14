def validate_question(q):
    if not q.get("title") or not q.get("description"):
        return False
    if q["answer"] not in q["options"]:
        return False
    return True