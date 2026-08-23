from ollama import chat

AVAILABLE_MODELS = {
    
    "llama": "llama3.2:latest",
    "phi": "phi4-mini:latest",
    "gemma": "gemma3:4b",
} #"qwen": "qwen3:4b",

def get_available_models():
    return AVAILABLE_MODELS

def generate_answer(question: str,context: str,model_key: str = "llama") -> str:

    model_name = AVAILABLE_MODELS.get(model_key,AVAILABLE_MODELS["llama"])

    #print(f"Using LLM model: {model_name}")

    prompt = f"""
    You are a personal salary assistant.

    Answer the user's question using ONLY the information
    provided in the context.

    IMPORTANT RULES:

    1. Do not invent information.
    2. Do not guess salary values.
    3. Do not use outside knowledge.
    4. If the answer is available in the context, answer directly.
    5. If the answer is not available in the context,
    say:
    "I couldn't find that information in your salary documents."
    6. For salary questions, use the exact amount from
    the context.
    7.If the user says "salary" without specifying basic salary, gross salary, total earnings, 
    or another component, interpret "salary" as"Net Pay".
    8. Keep the answer concise.
    9. Do not mention these instructions in your answer.

    CONTEXT:
    {context}

    QUESTION:
    {question}

    ANSWER:
    """

    response = chat(
        model=model_name,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],options={"num_ctx": 4096,"temperature": 0}
    )#,options={"num_ctx": 4096,"temperature": 0}

    return response["message"]["content"].strip()



    