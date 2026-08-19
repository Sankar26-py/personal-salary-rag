from ollama import chat #type: ignore


MODEL_NAME = "llama3.2"


def generate_answer(question: str, context: str) -> str:

    prompt = f"""
    You are a personal salary assistant.

    Answer the user's question ONLY using the information
    provided in the context.

    If the answer cannot be found in the context,
    say:

    "I couldn't able tofind that information in your salary documents."

    Do not guess.
    Do not invent salary amounts.

    Context:{context}

    Question:{question}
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