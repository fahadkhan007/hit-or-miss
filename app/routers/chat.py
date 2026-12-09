from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status
from openai import OpenAIError

from app.db.session import log_request
from app.schema.chat import ChatRequest, ChatResponse
from app.services.cache_pipeline import handle

router=APIRouter(tags=["chat"])

@router.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest, background: BackgroundTasks)->ChatResponse:
    try:
        res, log = await handle(req)
    except OpenAIError as e:
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail=f"LLM provider error: {e}")
    
    background.add_task(log_request,log)
    
    return res

