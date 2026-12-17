from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI
from app.api.routes.chat import router as chat_router
from app.api.routes.health import router as health_router

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app:FastAPI):
    """
    it runs when backend starts then shutdown when we stops 
    """
    logger.info("Starting the agent and loading retrieval resources")
    from app.agent.graph import build_agent
    app.state.agent = build_agent()
    logger.info("Agent is started...")
    try:
        yield
    finally:
        app.state.agent = None
        logger.info("Server is stopped.")

app = FastAPI(
    title="LangGraph - Agent State",
    version="1.0.0",
    description="API for agent state",
    lifespan=lifespan
)

app.include_router(chat_router)
app.include_router(health_router)



