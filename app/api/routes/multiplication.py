from fastapi import APIRouter

from app.schemas.multiplication import MultiplicationRequest, MultiplicationResponse
from app.services.calculator import multiply


router = APIRouter(prefix="/multiplication", tags=["Multiplication"])


@router.post("", response_model=MultiplicationResponse)
def calculate_multiplication(values: MultiplicationRequest) -> MultiplicationResponse:
    """Multiply two numbers and return their product."""
    return MultiplicationResponse(result=multiply(values.a, values.b))
