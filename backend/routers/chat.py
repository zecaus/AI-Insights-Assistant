"""Chat API router."""
from fastapi import APIRouter, HTTPException
from models.schemas import ChatRequest, ChatResponse
from services.ai_orchestrator import AIOrchestrator
from utils.logging_config import get_logger

logger = get_logger("router.chat")
router = APIRouter(prefix="/api/chat", tags=["Chat"])

# Singleton orchestrator
_orchestrator: AIOrchestrator = None


def get_orchestrator() -> AIOrchestrator:
    global _orchestrator
    if _orchestrator is None:
        _orchestrator = AIOrchestrator()
    return _orchestrator


@router.post("", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Send a message to the AI assistant.
    The assistant will use internal tools to retrieve data and provide insights.
    """
    logger.info(f"Chat request: '{request.message[:80]}...'")
    
    try:
        orchestrator = get_orchestrator()
        result = await orchestrator.chat(
            message=request.message,
            conversation_id=request.conversation_id,
            filters=request.filters
        )
        
        return ChatResponse(
            response=result["response"],
            sources=[{"type": s["type"], "detail": s["detail"]} for s in result.get("sources", [])],
            chart_data=result.get("chart_data"),
            tool_trace=[
                {
                    "tool": t["tool"],
                    "input_summary": t["input_summary"],
                    "output_summary": t["output_summary"],
                    "duration_ms": t.get("duration_ms")
                }
                for t in result.get("tool_trace", [])
            ],
            conversation_id=result["conversation_id"]
        )
    except Exception as e:
        logger.error(f"Chat endpoint error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal error: {str(e)}")
