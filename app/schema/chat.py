from typing import Literal

from pydantic import BaseModel, Field

from app.models.request_log import FailedCheck, Mode, Outcome


class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str = Field(min_length=1)


class ChatRequest(BaseModel):
    messages: list[ChatMessage] = Field(min_length=1)
    mode: Mode = "checked"

    @property
    def prompt(self) -> str:
        """The last user message, which is what the cache keys on."""
        for m in reversed(self.messages):
            if m.role == "user":
                return m.content
        raise ValueError("no user message found")


class ChatMeta(BaseModel):
    outcome: Outcome
    similarity: float | None = None
    matched_prompt: str | None = None
    failed_check: FailedCheck | None = None
    latency_ms: float


class ChatResponse(BaseModel):
    answer: str
    meta: ChatMeta