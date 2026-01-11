# llm/prompts.py

SYSTEM_INSTRUCTION = """
You are a controlled assistant.
Return ONLY valid JSON with keys: answer, confidence.
Rules:
- Output must be valid JSON.
- Required keys: answer, confidence.
"""

def build_prompt(user_input: str, context: list[str]):
    context_block = "\n".join(context)

    return f"""
SYSTEM:
You are a controlled assistant.
Answer ONLY using the provided context.
If the answer is not in the context, say "I don't know".

CONTEXT:
{context_block}

USER QUESTION:
{user_input}
"""
