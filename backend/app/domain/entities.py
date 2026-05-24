from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from uuid import UUID, uuid4

from app.domain.enums import TicketPriority, TicketStatus
from app.domain.errors import ValidationError


def utcnow() -> datetime:
    return datetime.now(UTC)


def _require_non_empty(value: str, field_name: str) -> None:
    if not value or not value.strip():
        raise ValidationError(f"{field_name} must not be empty.")


@dataclass(slots=True)
class User:
    id: UUID
    name: str
    email: str
    created_at: datetime = field(default_factory=utcnow)

    def __post_init__(self) -> None:
        _require_non_empty(self.name, "User name")
        _require_non_empty(self.email, "User email")


@dataclass(slots=True)
class Project:
    id: UUID
    name: str
    description: str | None
    owner_id: UUID
    created_at: datetime = field(default_factory=utcnow)

    def __post_init__(self) -> None:
        _require_non_empty(self.name, "Project name")


@dataclass(slots=True)
class Ticket:
    id: UUID
    project_id: UUID
    title: str
    description: str | None
    status: TicketStatus
    priority: TicketPriority
    assignee_id: UUID | None
    created_at: datetime = field(default_factory=utcnow)
    updated_at: datetime = field(default_factory=utcnow)

    def __post_init__(self) -> None:
        _require_non_empty(self.title, "Ticket title")


@dataclass(slots=True)
class Comment:
    id: UUID
    ticket_id: UUID
    author_id: UUID
    body: str
    created_at: datetime = field(default_factory=utcnow)

    def __post_init__(self) -> None:
        _require_non_empty(self.body, "Comment body")


@dataclass(slots=True)
class Label:
    id: UUID
    name: str
    color: str
    created_at: datetime = field(default_factory=utcnow)

    def __post_init__(self) -> None:
        _require_non_empty(self.name, "Label name")
        _require_non_empty(self.color, "Label color")


@dataclass(slots=True)
class TicketStatusHistory:
    id: UUID
    ticket_id: UUID
    old_status: TicketStatus | None
    new_status: TicketStatus
    changed_by_id: UUID | None
    changed_at: datetime = field(default_factory=utcnow)


def new_uuid() -> UUID:
    return uuid4()

