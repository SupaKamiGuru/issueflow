from __future__ import annotations

from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, status

from app.application.ports.repositories import UserRepository
from app.domain.entities import User
from app.domain.errors import NotFoundError
from app.interfaces.api.dependencies import get_user_repository
from app.interfaces.api.schemas import UserCreate, UserRead


router = APIRouter(prefix="/users", tags=["Users"])


@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(
    payload: UserCreate,
    repository: UserRepository = Depends(get_user_repository),
) -> UserRead:
    user = User(id=uuid4(), name=payload.name, email=payload.email)
    return UserRead.model_validate(repository.save(user))


@router.get("", response_model=list[UserRead])
def list_users(
    repository: UserRepository = Depends(get_user_repository),
) -> list[UserRead]:
    return [UserRead.model_validate(user) for user in repository.list_all()]


@router.get("/{user_id}", response_model=UserRead)
def get_user(
    user_id: UUID,
    repository: UserRepository = Depends(get_user_repository),
) -> UserRead:
    user = repository.get_by_id(user_id)
    if user is None:
        raise NotFoundError("User not found.")
    return UserRead.model_validate(user)
