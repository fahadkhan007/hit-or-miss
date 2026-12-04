from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db.session import engine, init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    
    yield
    
    await engine.dispose()
    
    

app = FastAPI(title="HIT-OR-MISS", lifespan=lifespan)




@app.get("/")
async def read_root():
    return {"Hello": "World"}