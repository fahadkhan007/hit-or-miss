import time

from app.models.request_log import FailedCheck, Outcome, RequestLog
from app.schema.chat import ChatMeta, ChatRequest, ChatResponse


def normalize(prompt: str)->str:
    return " ".join(prompt.split())

def estimate_tokens(prompt: str)->int:
    return max(1,len(prompt.split()) + 5)

def elapsed_ms(start: float)->float:
    return round((time.perf_counter()-start)*1000,1)


def build_result(
    req: ChatRequest,
    prompt: str,
    answer: str,
    outcome: Outcome,
    total_ms: float,
    cache_ms: float,
    *,
    similarity: float | None = None,
    matched: str | None = None,
    failed: FailedCheck | None = None,
    llm_ms: float | None = None,
    tokens_saved: int | None = None,
) -> tuple[ChatResponse, RequestLog]:
    """Build the client response and the database log row from one set of values,
    so the two can never disagree."""
    response = ChatResponse(
        answer=answer,
        meta=ChatMeta(
            outcome=outcome,
            similarity=similarity,
            matched_prompt=matched,
            failed_check=failed,
            latency_ms=total_ms,
        ),
    )
    log = RequestLog(
        prompt=prompt,
        mode=req.mode,
        outcome=outcome,
        similarity=similarity,
        matched_prompt=matched,
        failed_check=failed,
        cache_latency_ms=cache_ms,
        llm_latency_ms=llm_ms,
        tokens_saved=tokens_saved,
    ) # type: ignore
    return response, log