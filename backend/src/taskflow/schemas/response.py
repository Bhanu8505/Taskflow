from typing import Generic, TypeVar
from pydantic import BaseModel, ConfigDict

T = TypeVar("T")

class ErrorDetail(BaseModel):
    code: str
    message: str

class APIResponse(BaseModel, Generic[T]):
    result: T | None = None
    error: ErrorDetail | None = None

    model_config = ConfigDict(from_attributes=True)