from openai import OpenAI
from app.config import settings

if not settings.groq_api_key:
    client = None
else:
    client = OpenAI(
        api_key=settings.groq_api_key,
        base_url=settings.groq_base_url,
        timeout=30.0,
    )


def ask_groq(question: str) -> str:
    if client is None:
        raise ValueError("GROQ_API_KEY is missing")

    response = client.chat.completions.create(
        model=settings.groq_model,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful AI assistant. "
                    "Answer clearly and concisely. "
                    "Return plain text only. Do not use Markdown formatting."
                ),
            },
            {
                "role": "user",
                "content": question,
            },
        ],
        temperature=0.7,
    )

    answer = response.choices[0].message.content

    if not answer:
        raise RuntimeError("Empty response from Groq")

    return answer
