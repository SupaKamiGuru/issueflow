from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from uuid import UUID, uuid4

from app.application.ports.repositories import (
    TicketRepository,
    TicketStatusHistoryRepository,
)
from app.domain.entities import Ticket, TicketStatusHistory
from app.domain.enums import TicketStatus
from app.domain.errors import InvalidStatusTransitionError, NotFoundError


@dataclass(slots=True)
class ChangeTicketStatusCommand:
    ticket_id: UUID
    new_status: TicketStatus
    changed_by_id: UUID | None = None


class ChangeTicketStatusService:
    def __init__(
        self,
        *,
        ticket_repository: TicketRepository,
        status_history_repository: TicketStatusHistoryRepository,
    ) -> None:
        self._ticket_repository = ticket_repository
        self._status_history_repository = status_history_repository

    def execute(self, command: ChangeTicketStatusCommand) -> Ticket:
        ticket = self._ticket_repository.get_by_id(command.ticket_id)
        if ticket is None:
            raise NotFoundError("Ticket not found.")

        if ticket.status == TicketStatus.DONE and command.new_status == TicketStatus.OPEN:
            raise InvalidStatusTransitionError(
                "DONE tickets cannot be moved back to OPEN."
            )

        old_status = ticket.status
        ticket.status = command.new_status
        ticket.updated_at = datetime.now(UTC)
        saved_ticket = self._ticket_repository.save(ticket)

        history_entry = TicketStatusHistory(
            id=uuid4(),
            ticket_id=saved_ticket.id,
            old_status=old_status,
            new_status=command.new_status,
            changed_by_id=command.changed_by_id,
        )
        self._status_history_repository.save(history_entry)

        return saved_ticket
