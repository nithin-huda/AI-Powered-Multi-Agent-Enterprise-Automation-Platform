from fastapi import APIRouter
from app.graph.workflow import app_graph
from app.graph.state import WorkflowState

router = APIRouter()

@router.post("/orchestrate")
async def orchestrate(instruction: dict):
    # Initialize state
    initial_state: WorkflowState = {
        "user_instruction": instruction.get("text", ""),
        "plan": [],
        "results": [],
        "status": "STARTED"
    }
    
    # Run graph
    result = app_graph.invoke(initial_state)
    
    return {
        "status": result["status"],
        "plan": result["plan"]
    }
