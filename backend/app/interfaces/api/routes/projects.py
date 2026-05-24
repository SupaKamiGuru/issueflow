from __future__ import annotations

from uuid import UUID, uuid4

from fastapi import APIRouter, Depends

from app.application.ports.repositories import ProjectRepository, UserRepository
from app.domain.entities import Project
from app.domain.errors import NotFoundError
from app.interfaces.api.dependencies import get_project_repository, get_user_repository
from app.interfaces.api.schemas import ProjectCreate, ProjectRead


router = APIRouter(prefix="/projects", tags=["Projects"])


@router.post("", response_model=ProjectRead, status_code=201)
def create_project(
    payload: ProjectCreate,
    project_repository: ProjectRepository = Depends(get_project_repository),
    user_repository: UserRepository = Depends(get_user_repository),
) -> ProjectRead:
    if user_repository.get_by_id(payload.owner_id) is None:
        raise NotFoundError("Owner not found.")

    project = Project(
        id=uuid4(),
        name=payload.name,
        description=payload.description,
        owner_id=payload.owner_id,
    )
    return ProjectRead.model_validate(project_repository.save(project))


@router.get("", response_model=list[ProjectRead])
def list_projects(
    project_repository: ProjectRepository = Depends(get_project_repository),
) -> list[ProjectRead]:
    return [ProjectRead.model_validate(project) for project in project_repository.list_all()]


@router.get("/{project_id}", response_model=ProjectRead)
def get_project(
    project_id: UUID,
    project_repository: ProjectRepository = Depends(get_project_repository),
) -> ProjectRead:
    project = project_repository.get_by_id(project_id)
    if project is None:
        raise NotFoundError("Project not found.")
    return ProjectRead.model_validate(project)
