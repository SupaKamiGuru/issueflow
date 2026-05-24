from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from uuid import UUID, uuid4

import pytest

from app.application.services.add_comment import AddCommentCommand, AddCommentService
from app.domain.entities import Comment, Ticket, User
from app.domain.enums import TicketPriority, TicketStatus
from app.domain.errors import NotFoundError, ValidationError


@dataclass
class InMemoryTicketRepository:
    tickets: dict[UUID, Ticket]

    def get_by_id(self, ticket_id: UUID) -> Ticket | None:
        return self.tickets.get(ticket_id)

    def save(self, ticket: Ticket) -> Ticket:
        self.tickets[ticket.id] = ticket
        return ticket


@dataclass
class InMemoryUserRepository:
    users: dict[UUID, User]

    def get_by_id(self, user_id: UUID) -> User | None:
        return self.users.get(user_id)


@dataclass
class InMemoryCommentRepository:
    comments: list[Comment]

    def save(self, comment: Comment) -> Comment:
        self.comments.append(comment)
        return comment


def build_service(
    *,
    ticket: Ticket | None = None,
    author: User | None = None,
) -> tuple[AddCommentService, InMemoryCommentRepository]:
    ticket_repository = InMemoryTicketRepository({})
    user_repository = InMemoryUserRepository({})
    comment_repository = InMemoryCommentRepository([])
    service = AddCommentService(
        ticket_repository=ticket_repository,
        user_repository=user_repository,
        comment_repository=comment_repository,
    )
    if ticket is not None:
        ticket_repository.tickets[ticket.id] = ticket
    if author is not None:
        user_repository.users[author.id] = author
    return service, comment_repository


def test_add_comment_successfully() -> None:
    ticket_id = uuid4()
    author_id = uuid4()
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
    author = User(id=author_id, name="Alice", email="alice@example.com")
    service, comment_repository = build_service(ticket=ticket, author=author)

    comment = service.execute(
        AddCommentCommand(
            ticket_id=ticket_id,
            author_id=author_id,
            body="Looks good to me.",
        )
    )

    assert comment.ticket_id == ticket_id
    assert comment.author_id == author_id
    assert comment.body == "Looks good to me."
    assert comment_repository.comments == [comment]


def test_add_comment_rejects_unknown_ticket() -> None:
    author = User(id=uuid4(), name="Alice", email="alice@example.com")
    service, _ = build_service(author=author)

    with pytest.raises(NotFoundError):
        service.execute(
            AddCommentCommand(
                ticket_id=uuid4(),
                author_id=author.id,
                body="Looks good to me.",
            )
        )


def test_add_comment_rejects_unknown_author() -> None:
    ticket = Ticket(
        id=uuid4(),
        project_id=uuid4(),
        title="Investigate bug",
        description=None,
        status=TicketStatus.OPEN,
        priority=TicketPriority.MEDIUM,
        assignee_id=None,
        created_at=datetime.now(UTC),
        updated_at=datetime.now(UTC),
    )
    service, _ = build_service(ticket=ticket)

    with pytest.raises(NotFoundError):
        service.execute(
            AddCommentCommand(
                ticket_id=ticket.id,
                author_id=uuid4(),
                body="Looks good to me.",
            )
        )


def test_add_comment_rejects_empty_body() -> None:
    ticket = Ticket(
        id=uuid4(),
        project_id=uuid4(),
        title="Investigate bug",
        description=None,
        status=TicketStatus.OPEN,
        priority=TicketPriority.MEDIUM,
        assignee_id=None,
        created_at=datetime.now(UTC),
        updated_at=datetime.now(UTC),
    )
    author = User(id=uuid4(), name="Alice", email="alice@example.com")
    service, _ = build_service(ticket=ticket, author=author)

    with pytest.raises(ValidationError):
        service.execute(
            AddCommentCommand(
                ticket_id=ticket.id,
                author_id=author.id,
                body="   ",
            )
        )

