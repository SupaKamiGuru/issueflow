from __future__ import annotations

from dataclasses import dataclass
from uuid import UUID, uuid4

import pytest

from app.application.services.create_ticket import CreateTicketCommand, CreateTicketService
from app.domain.entities import Project, Ticket, TicketStatusHistory, User
from app.domain.enums import TicketPriority, TicketStatus
from app.domain.errors import NotFoundError, ValidationError


@dataclass
class InMemoryUserRepository:
    users: dict[UUID, User]

    def get_by_id(self, user_id: UUID) -> User | None:
        return self.users.get(user_id)


@dataclass
class InMemoryProjectRepository:
    projects: dict[UUID, Project]

    def get_by_id(self, project_id: UUID) -> Project | None:
        return self.projects.get(project_id)


@dataclass
class InMemoryTicketRepository:
    tickets: dict[UUID, Ticket]

    def get_by_id(self, ticket_id: UUID) -> Ticket | None:
        return self.tickets.get(ticket_id)

    def save(self, ticket: Ticket) -> Ticket:
        self.tickets[ticket.id] = ticket
        return ticket


@dataclass
class InMemoryTicketStatusHistoryRepository:
    entries: list[TicketStatusHistory]

    def save(self, history_entry: TicketStatusHistory) -> TicketStatusHistory:
        self.entries.append(history_entry)
        return history_entry


def build_service(
    *,
    projects: dict[UUID, Project] | None = None,
    users: dict[UUID, User] | None = None,
) -> tuple[CreateTicketService, InMemoryTicketRepository, InMemoryTicketStatusHistoryRepository]:
    project_repository = InMemoryProjectRepository(projects or {})
    user_repository = InMemoryUserRepository(users or {})
    ticket_repository = InMemoryTicketRepository({})
    history_repository = InMemoryTicketStatusHistoryRepository([])
    service = CreateTicketService(
        project_repository=project_repository,
        ticket_repository=ticket_repository,
        status_history_repository=history_repository,
        user_repository=user_repository,
    )
    return service, ticket_repository, history_repository


def test_create_ticket_creates_open_ticket() -> None:
    project_id = uuid4()
    user_id = uuid4()
    service, ticket_repository, history_repository = build_service(
        projects={
            project_id: Project(
                id=project_id,
                name="Project",
                description=None,
                owner_id=user_id,
            )
        },
        users={
            user_id: User(id=user_id, name="Alice", email="alice@example.com"),
        },
    )

    ticket = service.execute(
        CreateTicketCommand(
            project_id=project_id,
            title="Investigate bug",
            description="Details",
            priority=TicketPriority.HIGH,
            assignee_id=user_id,
            created_by_id=user_id,
        )
    )

    assert ticket.status == TicketStatus.OPEN
    assert ticket_repository.tickets[ticket.id] is ticket
    assert len(history_repository.entries) == 1
    assert history_repository.entries[0].old_status is None
    assert history_repository.entries[0].new_status == TicketStatus.OPEN


def test_create_ticket_rejects_unknown_project() -> None:
    service, _, _ = build_service()

    with pytest.raises(NotFoundError):
        service.execute(
            CreateTicketCommand(
                project_id=uuid4(),
                title="Investigate bug",
            )
        )


def test_create_ticket_rejects_unknown_assignee() -> None:
    project_id = uuid4()
    owner_id = uuid4()
    service, _, _ = build_service(
        projects={
            project_id: Project(
                id=project_id,
                name="Project",
                description=None,
                owner_id=owner_id,
            )
        },
        users={
            owner_id: User(id=owner_id, name="Owner", email="owner@example.com"),
        },
    )

    with pytest.raises(NotFoundError):
        service.execute(
            CreateTicketCommand(
                project_id=project_id,
                title="Investigate bug",
                assignee_id=uuid4(),
                created_by_id=owner_id,
            )
        )


def test_create_ticket_rejects_empty_title() -> None:
    service, _, _ = build_service()

    with pytest.raises(ValidationError):
        service.execute(
            CreateTicketCommand(
                project_id=uuid4(),
                title="   ",
            )
        )


def test_create_ticket_records_status_history() -> None:
    project_id = uuid4()
    owner_id = uuid4()
    service, _, history_repository = build_service(
        projects={
            project_id: Project(
                id=project_id,
                name="Project",
                description=None,
                owner_id=owner_id,
            )
        },
        users={
            owner_id: User(id=owner_id, name="Owner", email="owner@example.com"),
        },
    )

    service.execute(
        CreateTicketCommand(
            project_id=project_id,
            title="Investigate bug",
            created_by_id=owner_id,
        )
    )

    assert len(history_repository.entries) == 1
    assert history_repository.entries[0].old_status is None
    assert history_repository.entries[0].new_status == TicketStatus.OPEN

