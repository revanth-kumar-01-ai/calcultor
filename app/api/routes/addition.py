from fastapi import APIRouter

from app.schemas.addition import AdditionRequest, AdditionResponse
from app.services.calculator import add


router = APIRouter(prefix="/addition", tags=["Addition"])


@router.post("", response_model=AdditionResponse)
def calculate_addition(values: AdditionRequest) -> AdditionResponse:
    """Add two numbers and return their sum."""
    return AdditionResponse(result=add(values.a, values.b))
