from fastapi import FastAPI

from app.api.routes.addition import router as addition_router
from app.api.routes.multiplication import router as multiplication_router
from app.api.routes.subtraction import router as subtraction_router


app = FastAPI(
    title="Calculator API",
    description="Add, subtract, or multiply two numbers.",
    version="1.0.0",
)

app.include_router(addition_router, prefix="/api/v1")
app.include_router(subtraction_router, prefix="/api/v1")
app.include_router(multiplication_router, prefix="/api/v1")
