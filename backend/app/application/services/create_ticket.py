from __future__ import annotations

from dataclasses import dataclass
from uuid import UUID, uuid4

from app.application.ports.repositories import (
    ProjectRepository,
    TicketRepository,
    TicketStatusHistoryRepository,
    UserRepository,
)
from app.domain.entities import Ticket, TicketStatusHistory
from app.domain.enums import TicketPriority, TicketStatus
from app.domain.errors import NotFoundError, ValidationError


@dataclass(slots=True)
class CreateTicketCommand:
    project_id: UUID
    title: str
    description: str | None = None
    priority: TicketPriority = TicketPriority.MEDIUM
    assignee_id: UUID | None = None
    created_by_id: UUID | None = None


class CreateTicketService:
    def __init__(
        self,
        *,
        project_repository: ProjectRepository,
        ticket_repository: TicketRepository,
        status_history_repository: TicketStatusHistoryRepository,
        user_repository: UserRepository,
    ) -> None:
        self._project_repository = project_repository
        self._ticket_repository = ticket_repository
        self._status_history_repository = status_history_repository
        self._user_repository = user_repository

    def execute(self, command: CreateTicketCommand) -> Ticket:
        if not command.title or not command.title.strip():
            raise ValidationError("Ticket title must not be empty.")

        if self._project_repository.get_by_id(command.project_id) is None:
            raise NotFoundError("Project not found.")

        if command.assignee_id is not None:
            if self._user_repository.get_by_id(command.assignee_id) is None:
                raise NotFoundError("Assignee not found.")

        if command.created_by_id is not None:
            if self._user_repository.get_by_id(command.created_by_id) is None:
                raise NotFoundError("Creator not found.")

        ticket = Ticket(
            id=uuid4(),
            project_id=command.project_id,
            title=command.title,
            description=command.description,
            status=TicketStatus.OPEN,
            priority=command.priority,
            assignee_id=command.assignee_id,
        )
        saved_ticket = self._ticket_repository.save(ticket)

        history_entry = TicketStatusHistory(
            id=uuid4(),
            ticket_id=saved_ticket.id,
            old_status=None,
            new_status=TicketStatus.OPEN,
            changed_by_id=command.created_by_id,
        )
        self._status_history_repository.save(history_entry)

        return saved_ticket
