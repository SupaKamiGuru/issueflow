from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends

from app.application.ports.repositories import CommentRepository, TicketRepository
from app.application.services.add_comment import AddCommentCommand
from app.application.services.change_ticket_status import ChangeTicketStatusCommand
from app.application.services.create_ticket import CreateTicketCommand
from app.domain.errors import NotFoundError
from app.interfaces.api.dependencies import (
    get_add_comment_service,
    get_change_ticket_status_service,
    get_comment_repository,
    get_create_ticket_service,
    get_ticket_repository,
)
from app.interfaces.api.schemas import (
    CommentCreate,
    CommentRead,
    TicketCreate,
    TicketRead,
    TicketStatusUpdate,
)


router = APIRouter(prefix="/tickets", tags=["Tickets"])


@router.post("", response_model=TicketRead, status_code=201)
def create_ticket(
    payload: TicketCreate,
    service=Depends(get_create_ticket_service),
) -> TicketRead:
    ticket = service.execute(
        CreateTicketCommand(
            project_id=payload.project_id,
            title=payload.title,
            description=payload.description,
            priority=payload.priority,
            assignee_id=payload.assignee_id,
            created_by_id=payload.created_by_id,
        )
    )
    return TicketRead.model_validate(ticket)


@router.get("", response_model=list[TicketRead])
def list_tickets(
    ticket_repository: TicketRepository = Depends(get_ticket_repository),
) -> list[TicketRead]:
    return [TicketRead.model_validate(ticket) for ticket in ticket_repository.list_all()]


@router.get("/{ticket_id}", response_model=TicketRead)
def get_ticket(
    ticket_id: UUID,
    ticket_repository: TicketRepository = Depends(get_ticket_repository),
) -> TicketRead:
    ticket = ticket_repository.get_by_id(ticket_id)
    if ticket is None:
        raise NotFoundError("Ticket not found.")
    return TicketRead.model_validate(ticket)


@router.patch("/{ticket_id}/status", response_model=TicketRead)
def change_ticket_status(
    ticket_id: UUID,
    payload: TicketStatusUpdate,
    service=Depends(get_change_ticket_status_service),
) -> TicketRead:
    ticket = service.execute(
        ChangeTicketStatusCommand(
            ticket_id=ticket_id,
            new_status=payload.new_status,
            changed_by_id=payload.changed_by_id,
        )
    )
    return TicketRead.model_validate(ticket)


@router.post("/{ticket_id}/comments", response_model=CommentRead, status_code=201)
def add_comment(
    ticket_id: UUID,
    payload: CommentCreate,
    service=Depends(get_add_comment_service),
) -> CommentRead:
    comment = service.execute(
        AddCommentCommand(
            ticket_id=ticket_id,
            author_id=payload.author_id,
            body=payload.body,
        )
    )
    return CommentRead.model_validate(comment)


@router.get("/{ticket_id}/comments", response_model=list[CommentRead])
def list_ticket_comments(
    ticket_id: UUID,
    ticket_repository: TicketRepository = Depends(get_ticket_repository),
    comment_repository: CommentRepository = Depends(get_comment_repository),
) -> list[CommentRead]:
    if ticket_repository.get_by_id(ticket_id) is None:
        raise NotFoundError("Ticket not found.")
    return [
        CommentRead.model_validate(comment)
        for comment in comment_repository.list_by_ticket_id(ticket_id)
    ]

