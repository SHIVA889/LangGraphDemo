from fastapi import APIRouter, Request, status, HTTPException

router = APIRouter(tags=["health"])

@router.get("/health")
def health(request:Request)->dict[str, str]:
    agent = getattr(request.app.state, "agent", None)
    if agent is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Agent is not ready"
        )
    return {
        "status":"ok"
    }



