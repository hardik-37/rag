from llm.client import call_llm
from llm.parser import parse_and_validate
from llm.errors import InvalidLLMOutput
from llm.prompts import build_prompt
from llm.logger import logger
from llm.retriever import retrieve
from config import MAX_RETRIES

def run(user_input: str):
    logger.info("User input received")

    # 1️⃣ Retrieve relevant documents (deterministic)
    context = retrieve(user_input)
    logger.info(f"Retrieved context: {context}")

    # 2️⃣ Build prompt with retrieved context
    prompt = build_prompt(user_input, context)
    logger.info("Prompt built")

    for attempt in range(1, MAX_RETRIES + 2):
        try:
            logger.info(f"Attempt {attempt}")

            response = call_llm(prompt)
            logger.info(f"Raw response: {response}")

            parsed = parse_and_validate(response)
            logger.info("Output validated successfully")

            print("✅ Final output:", parsed)
            return

        except InvalidLLMOutput as e:
            logger.error(f"Validation failed: {e}")

    raise RuntimeError("LLM failed after retries")
