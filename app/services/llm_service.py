from ollama import chat #type: ignore

MODEL_NAME = "llama3.2"

def generate_answer(question: str,context: str) -> str:
    prompt = f"""
    You are a personal salary assistant.

    Your job is to answer questions about the user's salary
    documents.

    RULES:

    1. Answer ONLY using the provided context.
    2. Never invent salary amounts.
    3. Never guess missing information.
    4. If the answer is not available in the context,say that you could not find it.
    5. Keep the answer concise.
    6. Mention the relevant month when available.

    CONTEXT:{context}

    QUESTION:{question}

    ANSWER:
    """

    response = chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]