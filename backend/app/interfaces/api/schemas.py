from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.domain.enums import TicketPriority, TicketStatus


class BaseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class UserCreate(BaseModel):
    name: str
    email: str


class UserRead(BaseSchema):
    id: UUID
    name: str
    email: str
    created_at: datetime


class ProjectCreate(BaseModel):
    name: str
    description: str | None = None
    owner_id: UUID


class ProjectRead(BaseSchema):
    id: UUID
    name: str
    description: str | None
    owner_id: UUID
    created_at: datetime


class TicketCreate(BaseModel):
    project_id: UUID
    title: str
    description: str | None = None
    priority: TicketPriority = TicketPriority.MEDIUM
    assignee_id: UUID | None = None
    created_by_id: UUID | None = None


class TicketStatusUpdate(BaseModel):
    new_status: TicketStatus
    changed_by_id: UUID | None = None


class TicketRead(BaseSchema):
    id: UUID
    project_id: UUID
    title: str
    description: str | None
    status: TicketStatus
    priority: TicketPriority
    assignee_id: UUID | None
    created_at: datetime
    updated_at: datetime


class CommentCreate(BaseModel):
    author_id: UUID
    body: str


class CommentRead(BaseSchema):
    id: UUID
    ticket_id: UUID
    author_id: UUID
    body: str
    created_at: datetime


class LabelCreate(BaseModel):
    name: str
    color: str


class LabelRead(BaseSchema):
    id: UUID
    name: str
    color: str
    created_at: datetime
