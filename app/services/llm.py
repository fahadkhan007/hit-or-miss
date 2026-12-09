from dataclasses import dataclass

from openai import AsyncOpenAI

from app.core.config import settings

SYSTEM_PROMPT = "You are a helpful support assistant. Answer concisely."

client = AsyncOpenAI(
    api_key=settings.GROQ_API_KEY,
    base_url=settings.OPENAI_BASE_URL,
)


@dataclass
class LLMResult:
    answer: str
    tokens: int


async def complete(prompt: str) -> LLMResult:
    res = await client.chat.completions.create(
        model=settings.GROQ_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
    )
    return LLMResult(
        answer=res.choices[0].message.content or "",
        tokens=res.usage.total_tokens if res.usage else 0,
    )