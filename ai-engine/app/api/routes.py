from fastapi import APIRouter

router = APIRouter()

@router.post("/orchestrate")
async def orchestrate(instruction: dict):
    # This will be connected to LangGraph later
    return {"message": "Instruction received", "data": instruction}
