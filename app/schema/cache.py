from pydantic import BaseModel


class CachePayload(BaseModel):
    """What is stored with each Qdrant point."""
    prompt: str
    answer: str
    numbers: list[str] = []
    entities: list[str] = []
    negations: int = 0
    created_at: float


class CacheCandidate(BaseModel):
    """A Qdrant search result."""
    point_id: str
    score: float
    payload: CachePayload


class CheckResult(BaseModel):
    passed: bool
    failed_check: str | None = None