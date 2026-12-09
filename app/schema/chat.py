from pydantic import BaseModel, Field

from app.models.request_log import FailedCheck, Mode, Outcome


class ChatRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=2000)
    mode: Mode = "checked"


class ChatMeta(BaseModel):
    outcome: Outcome
    similarity: float | None = None
    matched_prompt: str | None = None
    failed_check: FailedCheck | None = None
    latency_ms: float


class ChatResponse(BaseModel):
    answer: str
    meta: ChatMeta