from pydantic import BaseModel


class MultiplicationRequest(BaseModel):
    a: float
    b: float


class MultiplicationResponse(BaseModel):
    result: float
