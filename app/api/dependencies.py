from typing import Any
from fastapi import HTTPException, status, Request


def get_agent(request:Request)->Any:
    """
    Gives routes access to the single agent created during startup
    """
    agent = getattr(request.app.state, "agent", None)
    if agent is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="the agent is still  starting . Please try agian shortly"
        )
    return agent 

"""If agent is ready it hands object over """
