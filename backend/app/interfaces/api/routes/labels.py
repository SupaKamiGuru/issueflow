from __future__ import annotations

from uuid import uuid4

from fastapi import APIRouter, Depends

from app.application.ports.repositories import LabelRepository
from app.domain.entities import Label
from app.interfaces.api.dependencies import get_label_repository
from app.interfaces.api.schemas import LabelCreate, LabelRead


router = APIRouter(prefix="/labels", tags=["Labels"])


@router.post("", response_model=LabelRead, status_code=201)
def create_label(
    payload: LabelCreate,
    label_repository: LabelRepository = Depends(get_label_repository),
) -> LabelRead:
    label = Label(id=uuid4(), name=payload.name, color=payload.color)
    return LabelRead.model_validate(label_repository.save(label))


@router.get("", response_model=list[LabelRead])
def list_labels(
    label_repository: LabelRepository = Depends(get_label_repository),
) -> list[LabelRead]:
    return [LabelRead.model_validate(label) for label in label_repository.list_all()]
