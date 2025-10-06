from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging
from sqlmodel import SQLModel
from app.core.config import settings
from app.db.session import async_engine
from app.api.v1 import transcripts, health
from contextlib import asynccontextmanager


logger = logging.getLogger("uvicorn")

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with async_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)
    yield

app = FastAPI(title=settings.APP_NAME, lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api")
app.include_router(transcripts.router, prefix="/api")


# @app.on_event("startup")
# async def on_startup():
#     async with async_engine.begin() as conn:
#         await conn.run_sync(SQLModel.metadata.create_all)
#     logger.info("DB ready")
