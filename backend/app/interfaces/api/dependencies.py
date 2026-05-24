from __future__ import annotations

from collections.abc import Generator

from fastapi import Depends, Request
from sqlalchemy.orm import Session

from app.application.ports.repositories import (
    CommentRepository,
    LabelRepository,
    ProjectRepository,
    TicketRepository,
    TicketStatusHistoryRepository,
    UserRepository,
)
from app.application.services.add_comment import AddCommentService
from app.application.services.change_ticket_status import ChangeTicketStatusService
from app.application.services.create_ticket import CreateTicketService
from app.infrastructure.database.repositories import (
    SqlAlchemyCommentRepository,
    SqlAlchemyLabelRepository,
    SqlAlchemyProjectRepository,
    SqlAlchemyTicketRepository,
    SqlAlchemyTicketStatusHistoryRepository,
    SqlAlchemyUserRepository,
)


def get_db_session(request: Request) -> Generator[Session, None, None]:
    session_factory = request.app.state.session_factory
    db = session_factory()
    try:
        yield db
    finally:
        db.close()


def get_user_repository(db: Session = Depends(get_db_session)) -> UserRepository:
    return SqlAlchemyUserRepository(db)


def get_project_repository(db: Session = Depends(get_db_session)) -> ProjectRepository:
    return SqlAlchemyProjectRepository(db)


def get_ticket_repository(db: Session = Depends(get_db_session)) -> TicketRepository:
    return SqlAlchemyTicketRepository(db)


def get_comment_repository(db: Session = Depends(get_db_session)) -> CommentRepository:
    return SqlAlchemyCommentRepository(db)


def get_status_history_repository(
    db: Session = Depends(get_db_session),
) -> TicketStatusHistoryRepository:
    return SqlAlchemyTicketStatusHistoryRepository(db)


def get_label_repository(db: Session = Depends(get_db_session)) -> LabelRepository:
    return SqlAlchemyLabelRepository(db)


def get_create_ticket_service(
    project_repository: ProjectRepository = Depends(get_project_repository),
    ticket_repository: TicketRepository = Depends(get_ticket_repository),
    status_history_repository: TicketStatusHistoryRepository = Depends(
        get_status_history_repository
    ),
    user_repository: UserRepository = Depends(get_user_repository),
) -> CreateTicketService:
    return CreateTicketService(
        project_repository=project_repository,
        ticket_repository=ticket_repository,
        status_history_repository=status_history_repository,
        user_repository=user_repository,
    )


def get_change_ticket_status_service(
    ticket_repository: TicketRepository = Depends(get_ticket_repository),
    status_history_repository: TicketStatusHistoryRepository = Depends(
        get_status_history_repository
    ),
) -> ChangeTicketStatusService:
    return ChangeTicketStatusService(
        ticket_repository=ticket_repository,
        status_history_repository=status_history_repository,
    )


def get_add_comment_service(
    ticket_repository: TicketRepository = Depends(get_ticket_repository),
    user_repository: UserRepository = Depends(get_user_repository),
    comment_repository: CommentRepository = Depends(get_comment_repository),
) -> AddCommentService:
    return AddCommentService(
        ticket_repository=ticket_repository,
        user_repository=user_repository,
        comment_repository=comment_repository,
    )

