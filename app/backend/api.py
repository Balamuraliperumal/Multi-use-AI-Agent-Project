from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from typing import List
from app.core.agent import agent_response
from app.config.settings import settings
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)

app = FastAPI(title="Multi-use AI Agent")

class AgentState(BaseModel):
    model_name:str
    system_prompt:str
    allow_search:bool
    messages:List[str]


@app.post("/agent_chat/")
def agent_endpoint(request: AgentState):
    logger.info(f"Received request for model: {request.model_name}")

    if request.model_name not in settings.ALLOWED_MODEL_NAMES:
        logger.warning("Invalid model name provided")
        raise HTTPException(status_code=400, detail="Invalid model name")
    try:
        response = agent_response(
            model_name=request.model_name,
            query=request.messages,
            allow_search=request.allow_search,
            system_prompt=request.system_prompt
        )
        logger.info("Agent response generated successfully")
        return {"response": response}
    except Exception as e:
        logger.error(f"Error generating agent response")
        raise HTTPException(status_code=500, detail=str(CustomException("Error generating agent response",error_detail=e)))
