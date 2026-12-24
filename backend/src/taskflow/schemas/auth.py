from typing import Annotated

from pydantic import BaseModel, EmailStr, Field

class LoginRequest(BaseModel):
    username: Annotated[EmailStr, Field()]
    password: Annotated[str, Field()]

class TokenResponse(BaseModel):
    access_token: str
    token_type: str