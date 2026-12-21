from typing import Annotated
from pydantic import BaseModel, Field, EmailStr, ConfigDict

from taskflow.core.enums import UserRole

class UserCreate(BaseModel):
    name: Annotated[str, Field(min_length=2, max_length=100)]
    email: Annotated[EmailStr, Field()]
    password: Annotated[str, Field(min_length=8)]

class UserUpdate(BaseModel):
    name: Annotated[str|None, Field(min_length=2, max_length=100)] = None

class UserResponse(BaseModel):
    id: Annotated[int, Field()]
    name: Annotated[str, Field(min_length=2, max_length=100)]
    email: Annotated[EmailStr, Field()]
    is_active: Annotated[bool, Field()]
    role: Annotated[UserRole, Field()]

    model_config = ConfigDict(from_attributes=True)