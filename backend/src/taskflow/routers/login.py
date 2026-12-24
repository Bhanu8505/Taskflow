from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from taskflow.models.user import User
from taskflow.schemas.auth import LoginRequest, TokenResponse
from taskflow.database.database import get_db
from taskflow.core.security import verify_password
from taskflow.core.security import create_access_token
from taskflow.utils.response import success_response
from taskflow.schemas.response import APIResponse

router = APIRouter(prefix="/auth",tags=["auth"])

@router.post("/login", response_model=APIResponse[TokenResponse])
async def login(credentials: OAuth2PasswordRequestForm = Depends(), db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.email == credentials.username))

    user = result.scalar_one_or_none()
    if not user or not verify_password(credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_NOT_FOUND,
            detail = "Invalid Email or Username"
        )

    access_token = create_access_token({"sub": str(user.id)})

    return success_response({
        "access_token":access_token,
        "token_type": "bearer"
    })
    
