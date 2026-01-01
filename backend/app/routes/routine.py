from fastapi import APIRouter
from backend.app.schemas.routine import RoutineRequest
from backend.app.services.openai_service import generate_routine

router = APIRouter(prefix="/routine", tags=["Routine"])

@router.post("/generate")
def generate(req: RoutineRequest):
    return {
        "result": generate_routine(req.user_input)
    }
