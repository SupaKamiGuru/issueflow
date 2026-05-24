from __future__ import annotations

from typing import Protocol
from uuid import UUID

from app.domain.entities import (
    Comment,
    Label,
    Project,
    Ticket,
    TicketStatusHistory,
    User,
)


class UserRepository(Protocol):
    def get_by_id(self, user_id: UUID) -> User | None: ...

    def list_all(self) -> list[User]: ...

    def save(self, user: User) -> User: ...


class ProjectRepository(Protocol):
    def get_by_id(self, project_id: UUID) -> Project | None: ...

    def list_all(self) -> list[Project]: ...

    def save(self, project: Project) -> Project: ...


class TicketRepository(Protocol):
    def get_by_id(self, ticket_id: UUID) -> Ticket | None: ...

    def list_all(self) -> list[Ticket]: ...

    def save(self, ticket: Ticket) -> Ticket: ...


class CommentRepository(Protocol):
    def list_by_ticket_id(self, ticket_id: UUID) -> list[Comment]: ...

    def save(self, comment: Comment) -> Comment: ...


class TicketStatusHistoryRepository(Protocol):
    def save(self, history_entry: TicketStatusHistory) -> TicketStatusHistory: ...


class LabelRepository(Protocol):
    def get_by_id(self, label_id: UUID) -> Label | None: ...

    def list_all(self) -> list[Label]: ...

    def save(self, label: Label) -> Label: ...

