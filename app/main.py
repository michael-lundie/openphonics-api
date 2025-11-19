from __future__ import annotations

import json
from contextlib import asynccontextmanager
from typing import AsyncGenerator, Dict, List

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1 import api_v1_router
from app.core.config import get_settings
from app.models.phonics_model import Phonic
from app.logger import create_logger, logger


settings = get_settings()

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    # Startup: load phonics data
    with settings.data_file.open(encoding="utf-8") as f:
        raw_data = json.load(f)

    phonics: List[Phonic] = [Phonic(**item) for item in raw_data]
    phonics_by_id: Dict[str, Phonic] = {p.id: p for p in phonics}
    categories: List[str] = sorted({p.category for p in phonics})

    app.state.phonics_by_id = phonics_by_id
    app.state.categories = categories

    yield
    # Shutdown:
    logger.info(f"Shutting down {settings.project_name}")


create_logger()

app = FastAPI(
    title=settings.project_name,
    version=settings.version,
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -> Note that endpoints are defined in api packages' __init__.py files
app.include_router(api_v1_router, prefix=settings.api_prefix)

@app.get("/")
def root():
    return {
        "name": settings.project_name,
        "version": settings.version,
        "message": "Welcome to the Open International Phonics Library API (oiPL).",
        "docs_url": "/docs",
        "api_prefix": settings.api_prefix,
    }


# CLI run (for local testing)
def main():
    import uvicorn
    logger.info("🚀 Running dev server via main()")
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True,
                log_level="info")


if __name__ == "__main__":
    main()
