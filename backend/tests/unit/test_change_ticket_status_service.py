from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from uuid import UUID, uuid4

import pytest

from app.application.services.change_ticket_status import (
    ChangeTicketStatusCommand,
    ChangeTicketStatusService,
)
from app.domain.entities import Ticket, TicketStatusHistory
from app.domain.enums import TicketPriority, TicketStatus
from app.domain.errors import InvalidStatusTransitionError, NotFoundError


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
    ticket: Ticket | None = None,
) -> tuple[ChangeTicketStatusService, InMemoryTicketRepository, InMemoryTicketStatusHistoryRepository]:
    ticket_repository = InMemoryTicketRepository({})
    history_repository = InMemoryTicketStatusHistoryRepository([])
    service = ChangeTicketStatusService(
        ticket_repository=ticket_repository,
        status_history_repository=history_repository,
    )
    if ticket is not None:
        ticket_repository.tickets[ticket.id] = ticket
    return service, ticket_repository, history_repository


def test_change_ticket_status_successfully() -> None:
    ticket_id = uuid4()
    ticket = Ticket(
        id=ticket_id,
        project_id=uuid4(),
        title="Investigate bug",
        description=None,
        status=TicketStatus.OPEN,
        priority=TicketPriority.MEDIUM,
        assignee_id=None,
        created_at=datetime.now(UTC),
        updated_at=datetime.now(UTC),
    )
    service, ticket_repository, history_repository = build_service(ticket)

    updated_ticket = service.execute(
        ChangeTicketStatusCommand(
            ticket_id=ticket_id,
            new_status=TicketStatus.IN_PROGRESS,
            changed_by_id=uuid4(),
        )
    )

    assert updated_ticket.status == TicketStatus.IN_PROGRESS
    assert ticket_repository.tickets[ticket_id].status == TicketStatus.IN_PROGRESS
    assert len(history_repository.entries) == 1
    assert history_repository.entries[0].old_status == TicketStatus.OPEN
    assert history_repository.entries[0].new_status == TicketStatus.IN_PROGRESS


def test_change_ticket_status_creates_history_entry() -> None:
    ticket_id = uuid4()
    ticket = Ticket(
        id=ticket_id,
        project_id=uuid4(),
        title="Investigate bug",
        description=None,
        status=TicketStatus.OPEN,
        priority=TicketPriority.MEDIUM,
        assignee_id=None,
        created_at=datetime.now(UTC),
        updated_at=datetime.now(UTC),
    )
    service, _, history_repository = build_service(ticket)

    service.execute(
        ChangeTicketStatusCommand(
            ticket_id=ticket_id,
            new_status=TicketStatus.REVIEW,
            changed_by_id=uuid4(),
        )
    )

    assert len(history_repository.entries) == 1
    assert history_repository.entries[0].old_status == TicketStatus.OPEN
    assert history_repository.entries[0].new_status == TicketStatus.REVIEW


def test_change_done_ticket_back_to_open_is_rejected() -> None:
    ticket_id = uuid4()
    ticket = Ticket(
        id=ticket_id,
        project_id=uuid4(),
        title="Investigate bug",
        description=None,
        status=TicketStatus.DONE,
        priority=TicketPriority.MEDIUM,
        assignee_id=None,
        created_at=datetime.now(UTC),
        updated_at=datetime.now(UTC),
    )
    service, _, _ = build_service(ticket)

    with pytest.raises(InvalidStatusTransitionError):
        service.execute(
            ChangeTicketStatusCommand(
                ticket_id=ticket_id,
                new_status=TicketStatus.OPEN,
            )
        )


def test_change_ticket_status_rejects_unknown_ticket() -> None:
    service, _, _ = build_service()

    with pytest.raises(NotFoundError):
        service.execute(
            ChangeTicketStatusCommand(
                ticket_id=uuid4(),
                new_status=TicketStatus.REVIEW,
            )
        )

