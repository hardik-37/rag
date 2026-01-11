# llm/retriever.py

DOCUMENTS = [
    "Polymorphism allows objects to take many forms in object-oriented programming.",
    "Inheritance enables a class to acquire properties of another class.",
    "Encapsulation hides internal implementation details."
]

def retrieve(query: str, top_k: int = 1) -> list[str]:
    """
    Very simple retriever.
    Returns documents that contain query keywords.
    Deterministic on purpose.
    """
    results = []

    for doc in DOCUMENTS:
        if any(word.lower() in doc.lower() for word in query.split()):
            results.append(doc)

    return results[:top_k]
