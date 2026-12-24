from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from taskflow.schemas.user import UserCreate, UserResponse, UserUpdate
from taskflow.models.user import User
from taskflow.database.database import get_db
from taskflow.core.security import hash_password
from taskflow.core.dependencies import get_current_user
from taskflow.utils.response import success_response
from taskflow.schemas.response import APIResponse

router = APIRouter(prefix="/users",tags=["users"])

@router.post("/create_user", response_model=APIResponse[UserResponse], status_code=status.HTTP_201_CREATED)
async def create_user(
        user_data: UserCreate,
        db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(User).where(User.email == user_data.email))

    existing_user = result.scalar_one_or_none()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    new_user = User(
        name=user_data.name,
        email=user_data.email,
        hashed_password=hash_password(user_data.password)
    )

    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)

    return success_response(UserResponse.model_validate(new_user))

@router.get("/me", response_model= APIResponse[UserResponse])
async def get_my_profile(current_user: User = Depends(get_current_user)):
    return success_response(UserResponse.model_validate(current_user))

@router.get("/{user_id}", response_model=APIResponse[UserResponse], status_code=status.HTTP_200_OK)
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):

    result = await db.execute(select(User).where(User.id == user_id))

    existing_user = result.scalar_one_or_none()

    if not existing_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return success_response(UserResponse.model_validate(existing_user))

@router.put("/{user_id}/update_user", response_model=APIResponse[UserResponse], status_code=status.HTTP_200_OK)
async def update_user(user_id: int, user_data: UserUpdate, db: AsyncSession = Depends(get_db)):

    result = await db.execute(select(User).where(User.id == user_id))

    existing_user = result.scalar_one_or_none()

    if not existing_user:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail="User not Found"
        )

    updated_data = user_data.model_dump(exclude_unset=True)

    for key, value in updated_data.items():
        setattr(existing_user, key, value)

    await db.commit()
    await db.refresh(existing_user)

    return success_response(UserResponse.model_validate(existing_user))

@router.delete("/{user_id}/delete_user", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int, db: AsyncSession = Depends(get_db)):

    result = await db.execute(select(User).where(User.id == user_id))

    existing_user = result.scalar_one_or_none()
    if not existing_user:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "User not Found"
        )

    await db.delete(existing_user)
    await db.commit()

    return None
