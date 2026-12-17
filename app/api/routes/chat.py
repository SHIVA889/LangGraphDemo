import asyncio
import logging
from typing import Any
from fastapi import FastAPI, Depends, HTTPException, status, APIRouter
from starlette.concurrency import run_in_threadpool
from app.api.dependencies import get_agent
from app.schema.chat import AskRequest, AskResponse

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1",tags=["chat"])

@router.post("/chat", response_model=AskResponse, status_code=status.HTTP_200_OK)
async def ask_question(payload:AskRequest,agent:Any = Depends(get_agent)) ->AskResponse:
    try:
        result = await run_in_threadpool(
            agent.invoke,
            {"questions":[payload.questions]}
        )

        return AskResponse(
            category=result["category"],
            documents=len(result.get("documents",[])),
            answer=result["answer"]
        )

    except KeyError as error:
        logger.exception("Agent returned incomplete response")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail = "the agent retuned an incomplte response"
        ) from error


    except Exception as error:
        logger.exception(" agent request failed")
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="unable to generate an answer right now "
        ) from error

    


