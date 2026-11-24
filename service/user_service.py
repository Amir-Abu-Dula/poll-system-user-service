from typing import List, Optional

from fastapi import HTTPException, status
from api.internal_api.poll_service import poll_service_api

from model.user import User
from repository import user_repository


async def create_user(user: User) -> User:
    existing_user: Optional[User] = await user_repository.get_user_by_email(user.email)
    if existing_user is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"User with email {user.email} already exists"
        )

    new_user_id: int = await user_repository.create_user(user)
    created_user: Optional[User] = await user_repository.get_user_by_id(new_user_id)
    if created_user is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="User was created but could not be read back"
        )
    return created_user


async def get_user_by_id(user_id: int) -> User:
    user: Optional[User] = await user_repository.get_user_by_id(user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    return user


async def get_all_users() -> List[User]:
    return await user_repository.get_all_users()


async def update_user(user_id: int, user: User) -> User:
    await get_user_by_id(user_id)

    user_with_email: Optional[User] = await user_repository.get_user_by_email(user.email)
    if user_with_email is not None and user_with_email.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"User with email {user.email} already exists"
        )

    updated_user: Optional[User] = await user_repository.update_user(user_id, user)
    if updated_user is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="User was updated but could not be read back"
        )
    return updated_user


async def delete_user_by_id(user_id: int) -> None:
    await get_user_by_id(user_id)
    await poll_service_api.delete_answers_by_user_id(user_id)
    await user_repository.delete_user_by_id(user_id)

async def register_user(user_id: int) -> User:
    user: User = await get_user_by_id(user_id)

    if user.is_registered:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"User with id {user_id} is already registered"
        )

    registered_user: Optional[User] = await user_repository.register_user(user_id)
    if registered_user is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="User was registered but could not be read back"
        )
    return registered_user