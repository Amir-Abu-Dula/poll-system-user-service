from typing import List

from fastapi import APIRouter, status

from model.user import User
from service import user_service

router: APIRouter = APIRouter(prefix="/user", tags=["user"])


@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
async def create_user(user: User) -> User:
    return await user_service.create_user(user)


@router.get("/", response_model=List[User], status_code=status.HTTP_200_OK)
async def get_all_users() -> List[User]:
    return await user_service.get_all_users()


@router.get("/{user_id}", response_model=User, status_code=status.HTTP_200_OK)
async def get_user_by_id(user_id: int) -> User:
    return await user_service.get_user_by_id(user_id)


@router.put("/{user_id}", response_model=User, status_code=status.HTTP_200_OK)
async def update_user(user_id: int, user: User) -> User:
    return await user_service.update_user(user_id, user)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user_by_id(user_id: int) -> None:
    await user_service.delete_user_by_id(user_id)

@router.post("/{user_id}/register", response_model=User, status_code=status.HTTP_200_OK)
async def register_user(user_id: int) -> User:
    return await user_service.register_user(user_id)