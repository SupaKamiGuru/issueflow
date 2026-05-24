from __future__ import annotations

from dataclasses import dataclass
from uuid import UUID, uuid4

from app.application.ports.repositories import (
    CommentRepository,
    TicketRepository,
    UserRepository,
)
from app.domain.entities import Comment
from app.domain.errors import NotFoundError, ValidationError


@dataclass(slots=True)
class AddCommentCommand:
    ticket_id: UUID
    author_id: UUID
    body: str


class AddCommentService:
    def __init__(
        self,
        *,
        ticket_repository: TicketRepository,
        user_repository: UserRepository,
        comment_repository: CommentRepository,
    ) -> None:
        self._ticket_repository = ticket_repository
        self._user_repository = user_repository
        self._comment_repository = comment_repository

    def execute(self, command: AddCommentCommand) -> Comment:
        if not command.body or not command.body.strip():
            raise ValidationError("Comment body must not be empty.")

        ticket = self._ticket_repository.get_by_id(command.ticket_id)
        if ticket is None:
            raise NotFoundError("Ticket not found.")

        author = self._user_repository.get_by_id(command.author_id)
        if author is None:
            raise NotFoundError("Author not found.")

        comment = Comment(
            id=uuid4(),
            ticket_id=ticket.id,
            author_id=author.id,
            body=command.body,
        )
        return self._comment_repository.save(comment)

