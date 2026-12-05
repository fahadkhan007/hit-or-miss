from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.models.request_log import FailedCheck, Mode, Outcome


class StatsResponse(BaseModel):
    total: int
    hits: int
    rejected: int
    misses: int
    hit_rate: float
    avg_cache_latency_ms: float | None = None
    avg_llm_latency_ms: float | None = None
    tokens_saved: int = 0


class LogEntry(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    created_at: datetime
    prompt: str
    mode: Mode
    outcome: Outcome
    similarity: float | None = None
    matched_prompt: str | None = None
    failed_check: FailedCheck | None = None
    cache_latency_ms: float | None = None
    llm_latency_ms: float | None = None
    tokens_saved: int | None = None