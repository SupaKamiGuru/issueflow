from __future__ import annotations

from datetime import UTC, datetime
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.application.ports.repositories import (
    CommentRepository,
    LabelRepository,
    ProjectRepository,
    TicketRepository,
    TicketStatusHistoryRepository,
    UserRepository,
)
from app.domain.entities import (
    Comment,
    Label,
    Project,
    Ticket,
    TicketStatusHistory,
    User,
)
from app.domain.enums import TicketPriority, TicketStatus
from app.infrastructure.database.models import (
    CommentModel,
    LabelModel,
    ProjectModel,
    TicketModel,
    TicketStatusHistoryModel,
    UserModel,
)


def _uuid(value: str | None) -> UUID | None:
    return UUID(value) if value is not None else None


def _utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=UTC)
    return value.astimezone(UTC)


def _user_to_domain(model: UserModel) -> User:
    return User(
        id=UUID(model.id),
        name=model.name,
        email=model.email,
        created_at=_utc(model.created_at),
    )


def _project_to_domain(model: ProjectModel) -> Project:
    return Project(
        id=UUID(model.id),
        name=model.name,
        description=model.description,
        owner_id=UUID(model.owner_id),
        created_at=_utc(model.created_at),
    )


def _ticket_to_domain(model: TicketModel) -> Ticket:
    return Ticket(
        id=UUID(model.id),
        project_id=UUID(model.project_id),
        title=model.title,
        description=model.description,
        status=TicketStatus(model.status),
        priority=TicketPriority(model.priority),
        assignee_id=_uuid(model.assignee_id),
        created_at=_utc(model.created_at),
        updated_at=_utc(model.updated_at),
    )


def _comment_to_domain(model: CommentModel) -> Comment:
    return Comment(
        id=UUID(model.id),
        ticket_id=UUID(model.ticket_id),
        author_id=UUID(model.author_id),
        body=model.body,
        created_at=_utc(model.created_at),
    )


def _label_to_domain(model: LabelModel) -> Label:
    return Label(
        id=UUID(model.id),
        name=model.name,
        color=model.color,
        created_at=_utc(model.created_at),
    )


def _history_to_domain(model: TicketStatusHistoryModel) -> TicketStatusHistory:
    return TicketStatusHistory(
        id=UUID(model.id),
        ticket_id=UUID(model.ticket_id),
        old_status=TicketStatus(model.old_status) if model.old_status is not None else None,
        new_status=TicketStatus(model.new_status),
        changed_by_id=_uuid(model.changed_by_id),
        changed_at=_utc(model.changed_at),
    )


class SqlAlchemyUserRepository(UserRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def get_by_id(self, user_id: UUID) -> User | None:
        model = self._session.get(UserModel, str(user_id))
        return _user_to_domain(model) if model is not None else None

    def list_all(self) -> list[User]:
        stmt = select(UserModel).order_by(UserModel.created_at, UserModel.name)
        return [_user_to_domain(model) for model in self._session.scalars(stmt).all()]

    def save(self, user: User) -> User:
        model = self._session.get(UserModel, str(user.id))
        if model is None:
            model = UserModel(
                id=str(user.id),
                name=user.name,
                email=user.email,
                created_at=user.created_at,
            )
            self._session.add(model)
        else:
            model.name = user.name
            model.email = user.email
            model.created_at = user.created_at
        self._session.commit()
        self._session.refresh(model)
        return _user_to_domain(model)


class SqlAlchemyProjectRepository(ProjectRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def get_by_id(self, project_id: UUID) -> Project | None:
        model = self._session.get(ProjectModel, str(project_id))
        return _project_to_domain(model) if model is not None else None

    def list_all(self) -> list[Project]:
        stmt = select(ProjectModel).order_by(ProjectModel.created_at, ProjectModel.name)
        return [_project_to_domain(model) for model in self._session.scalars(stmt).all()]

    def save(self, project: Project) -> Project:
        model = self._session.get(ProjectModel, str(project.id))
        if model is None:
            model = ProjectModel(
                id=str(project.id),
                name=project.name,
                description=project.description,
                owner_id=str(project.owner_id),
                created_at=project.created_at,
            )
            self._session.add(model)
        else:
            model.name = project.name
            model.description = project.description
            model.owner_id = str(project.owner_id)
            model.created_at = project.created_at
        self._session.commit()
        self._session.refresh(model)
        return _project_to_domain(model)


class SqlAlchemyTicketRepository(TicketRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def get_by_id(self, ticket_id: UUID) -> Ticket | None:
        model = self._session.get(TicketModel, str(ticket_id))
        return _ticket_to_domain(model) if model is not None else None

    def list_all(self) -> list[Ticket]:
        stmt = select(TicketModel).order_by(TicketModel.created_at, TicketModel.title)
        return [_ticket_to_domain(model) for model in self._session.scalars(stmt).all()]

    def save(self, ticket: Ticket) -> Ticket:
        model = self._session.get(TicketModel, str(ticket.id))
        if model is None:
            model = TicketModel(
                id=str(ticket.id),
                project_id=str(ticket.project_id),
                title=ticket.title,
                description=ticket.description,
                status=ticket.status.value,
                priority=ticket.priority.value,
                assignee_id=str(ticket.assignee_id) if ticket.assignee_id is not None else None,
                created_at=ticket.created_at,
                updated_at=ticket.updated_at,
            )
            self._session.add(model)
        else:
            model.project_id = str(ticket.project_id)
            model.title = ticket.title
            model.description = ticket.description
            model.status = ticket.status.value
            model.priority = ticket.priority.value
            model.assignee_id = str(ticket.assignee_id) if ticket.assignee_id is not None else None
            model.created_at = ticket.created_at
            model.updated_at = ticket.updated_at
        self._session.commit()
        self._session.refresh(model)
        return _ticket_to_domain(model)


class SqlAlchemyCommentRepository(CommentRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_by_ticket_id(self, ticket_id: UUID) -> list[Comment]:
        stmt = (
            select(CommentModel)
            .where(CommentModel.ticket_id == str(ticket_id))
            .order_by(CommentModel.created_at)
        )
        return [_comment_to_domain(model) for model in self._session.scalars(stmt).all()]

    def save(self, comment: Comment) -> Comment:
        model = CommentModel(
            id=str(comment.id),
            ticket_id=str(comment.ticket_id),
            author_id=str(comment.author_id),
            body=comment.body,
            created_at=comment.created_at,
        )
        self._session.add(model)
        self._session.commit()
        self._session.refresh(model)
        return _comment_to_domain(model)


class SqlAlchemyTicketStatusHistoryRepository(TicketStatusHistoryRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def save(self, history_entry: TicketStatusHistory) -> TicketStatusHistory:
        model = TicketStatusHistoryModel(
            id=str(history_entry.id),
            ticket_id=str(history_entry.ticket_id),
            old_status=history_entry.old_status.value if history_entry.old_status is not None else None,
            new_status=history_entry.new_status.value,
            changed_by_id=str(history_entry.changed_by_id)
            if history_entry.changed_by_id is not None
            else None,
            changed_at=history_entry.changed_at,
        )
        self._session.add(model)
        self._session.commit()
        self._session.refresh(model)
        return _history_to_domain(model)


class SqlAlchemyLabelRepository(LabelRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def get_by_id(self, label_id: UUID) -> Label | None:
        model = self._session.get(LabelModel, str(label_id))
        return _label_to_domain(model) if model is not None else None

    def list_all(self) -> list[Label]:
        stmt = select(LabelModel).order_by(LabelModel.created_at, LabelModel.name)
        return [_label_to_domain(model) for model in self._session.scalars(stmt).all()]

    def save(self, label: Label) -> Label:
        model = self._session.get(LabelModel, str(label.id))
        if model is None:
            model = LabelModel(
                id=str(label.id),
                name=label.name,
                color=label.color,
                created_at=label.created_at,
            )
            self._session.add(model)
        else:
            model.name = label.name
            model.color = label.color
            model.created_at = label.created_at
        self._session.commit()
        self._session.refresh(model)
        return _label_to_domain(model)

