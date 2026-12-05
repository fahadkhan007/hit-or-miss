from dataclasses import dataclass
from typing import cast

from openai import AsyncOpenAI
from openai.types.chat import ChatCompletionMessageParam

from app.core.config import settings
from app.schema.chat import ChatMessage

client=AsyncOpenAI(
    api_key=settings.GROQ_API_KEY,
    base_url=settings.OPENAI_BASE_URL,
)


@dataclass
class LLMResult:
    answer: str
    tokens: int
    
    
async def complete(messages: list[ChatMessage]) -> LLMResult:
    params=cast(
        list[ChatCompletionMessageParam],
        [m.model_dump() for m in messages]
    )
    res = await client.chat.completions.create(
        model=settings.GROQ_MODEL,
        messages=params,
    )
    
    return LLMResult(
        answer=res.choices[0].message.content or "",
        tokens=res.usage.total_tokens if res.usage else 0
    )
    
