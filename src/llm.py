
from google import genai
from config import GEMINI_API_KEY, GEMINI_MODEL

client = genai.Client(api_key=GEMINI_API_KEY)

def generate_answer(question, context):
    prompt = f"""
    You are a helpful PDF assistant.

    Answer the question using only the provided context.
    If the answer is not available in the context,
    say that the information is not available in the PDF.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    return response.text
