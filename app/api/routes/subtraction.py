from fastapi import APIRouter

from app.schemas.subtraction import SubtractionRequest, SubtractionResponse
from app.services.calculator import subtract


router = APIRouter(prefix="/subtraction", tags=["Subtraction"])


@router.post("", response_model=SubtractionResponse)
def calculate_subtraction(values: SubtractionRequest) -> SubtractionResponse:
    """Subtract b from a and return the result."""
    return SubtractionResponse(result=subtract(values.a, values.b))
