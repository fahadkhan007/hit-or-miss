from datetime import UTC, datetime
from typing import Annotated, Literal
from uuid import UUID, uuid4

from sqlalchemy import DateTime, String
from sqlmodel import Field, SQLModel

Mode = Literal["plain", "checked"]
Outcome = Literal["hit", "rejected", "miss"]
FailedCheck = Literal["numbers", "qualifiers", "entities", "negation", "intent"]
class RequestLog(SQLModel, table=True):
    id: Annotated[UUID, Field(default_factory=lambda: uuid4(), primary_key=True)] 
    prompt: str = Field(min_length=1)
    mode: str = Field(default="checked", sa_type=String(20))
    outcome: str = Field(sa_type=String(20))
    similarity: float | None = None
    matched_prompt: str | None = None
    failed_check: str | None = Field(default=None, sa_type=String(20))
    cache_latency_ms: float | None = None
    llm_latency_ms: float | None = None
    tokens_saved: int | None = None
    created_at: Annotated[datetime, Field(default_factory=lambda: datetime.now(UTC), sa_type=DateTime(timezone=True), index=True)]
    
    
    
    
    