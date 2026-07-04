import logging
import os
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from .config import get_settings
from .routers.health import router as health_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting Hugging Face Paper Curator API...")
    settings = get_settings()
    app.state.settings = settings
    logger.info("HF settings loaded")
    yield
    logger.info("HF API shutdown complete")


app = FastAPI(
    title="Hugging Face Paper Curator API",
    description="Production-grade Hugging Face paper curation backend",
    version=os.getenv("APP_VERSION", "0.1.0"),
    lifespan=lifespan,
)

app.include_router(health_router, prefix="/api/v1")


if __name__ == "__main__":
    uvicorn.run(app, port=8010, host="0.0.0.0")
