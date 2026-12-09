from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy import case, func
from sqlmodel import col, select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.db.session import get_session
from app.models.request_log import Mode, RequestLog
from app.schema.stats import LogEntry, StatsResponse

router = APIRouter(tags=["stats"])


@router.get("/stats", response_model=StatsResponse)
async def stats(
    session: Annotated[AsyncSession, Depends(get_session)],
    mode: Mode | None = None,
) -> StatsResponse:
    counts = select(
        func.count(col(RequestLog.id)),
        func.count(case((col(RequestLog.outcome) == "hit", 1))),
        func.count(case((col(RequestLog.outcome) == "rejected", 1))),
        func.count(case((col(RequestLog.outcome) == "miss", 1))),
    )
    timings = select(
        func.avg(col(RequestLog.cache_latency_ms)),
        func.avg(col(RequestLog.llm_latency_ms)),
        func.coalesce(func.sum(col(RequestLog.tokens_saved)), 0),
    )
    if mode:
        counts = counts.where(col(RequestLog.mode) == mode)
        timings = timings.where(col(RequestLog.mode) == mode)

    total, hits, rejected, misses = (await session.exec(counts)).one()
    avg_cache, avg_llm, saved = (await session.exec(timings)).one()

    return StatsResponse(
        total=total,
        hits=hits,
        rejected=rejected,
        misses=misses,
        hit_rate=round(hits / total, 4) if total else 0.0,
        avg_cache_latency_ms=round(avg_cache, 1) if avg_cache is not None else None,
        avg_llm_latency_ms=round(avg_llm, 1) if avg_llm is not None else None,
        tokens_saved=saved or 0
    )


@router.get("/logs", response_model=list[LogEntry])
async def logs(
    session: Annotated[AsyncSession, Depends(get_session)],
    limit: int = 20,
) -> list[RequestLog]:
    limit = max(1, min(limit, 200))
    result = await session.exec(
        select(RequestLog).order_by(col(RequestLog.created_at).desc()).limit(limit)
    )
    return list(result.all())