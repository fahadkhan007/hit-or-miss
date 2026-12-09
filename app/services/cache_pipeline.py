import time

from app.core.config import settings
from app.models.request_log import FailedCheck, RequestLog
from app.schema.cache import CachePayload
from app.schema.chat import ChatRequest, ChatResponse
from app.services import exact_cache, llm, vector_store
from app.services.checks import (
    count_negations,
    extract_entities,
    extract_numbers,
    run_checks,
)
from app.services.embedder import get_embedder
from app.utils.cache_pipeline_utils import (
    build_result,
    elapsed_ms,
    estimate_tokens,
    normalize,
)


async def handle(req: ChatRequest) -> tuple[ChatResponse, RequestLog]:
    start = time.perf_counter()
    prompt = normalize(req.prompt)

    # 1. exact match: no embedding, no Qdrant call
    if settings.USE_EXACT_CACHE:
        cached = exact_cache.get(prompt)
        if cached is not None:
            ms = elapsed_ms(start)
            return build_result(
                req, prompt, cached, "hit", ms, ms,
                similarity=1.0,
                matched=prompt,
                tokens_saved=estimate_tokens(cached),
            )

    # 2. semantic search
    vec = await get_embedder().aencode(prompt)
    candidates = await vector_store.search(vec, limit=3)
    best = candidates[0] if candidates else None
    similarity = round(best.score, 4) if best else None

    # 3. first candidate that is similar enough and passes the checks
    chosen = None
    failed: FailedCheck | None = None
    for c in candidates:
        if c.score < settings.SIMILARITY_THREASHOLD_SCORE:
            break  # results are sorted, so the rest are lower
        if req.mode == "plain":
            chosen = c
            break
        check = run_checks(prompt, c.payload.prompt)
        if check.passed:
            chosen = c
            break
        if failed is None:
            failed = check.failed_check

    cache_ms = elapsed_ms(start)

    # 4. hit: serve the cached answer
    if chosen:
        return build_result(
            req, prompt, chosen.payload.answer, "hit",
            elapsed_ms(start), cache_ms,
            similarity=round(chosen.score, 4),
            matched=chosen.payload.prompt,
            tokens_saved=estimate_tokens(chosen.payload.answer),
        )

    # 5. miss or rejected: ask the LLM, then save the new answer
    t = time.perf_counter()
    result = await llm.complete(prompt)
    llm_ms = elapsed_ms(t)

    exact_cache.put(prompt, result.answer)
    await vector_store.upsert(
        vec,
        CachePayload(
            prompt=prompt,
            answer=result.answer,
            numbers=extract_numbers(prompt),
            entities=extract_entities(prompt),
            negations=count_negations(prompt),
            created_at=time.time(),
        ),
    )

    return build_result(
        req, prompt, result.answer,
        "rejected" if failed else "miss",
        elapsed_ms(start), cache_ms,
        similarity=similarity,
        matched=best.payload.prompt if failed and best else None,
        failed=failed,
        llm_ms=llm_ms,
    )