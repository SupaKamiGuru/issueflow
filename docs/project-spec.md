# IssueFlow Project Specification

## 1. Project Name

IssueFlow

## 2. Short Description

IssueFlow is a minimal enterprise-style issue tracker for small software teams. It allows users to manage projects, tickets, labels, comments, assignments, and ticket status history.

## 3. Problem

Small software teams need a simple and transparent way to track issues and tasks. Many tools are either too complex for small teams or do not make the development process visible enough for learning and reflection.

IssueFlow solves a focused version of this problem: it provides just enough structure to create projects, manage tickets, discuss them through comments, and track status changes.

## 4. Target Users

- Student software teams
- Small project teams
- Developers who need a lightweight internal issue tracker
- Course project teams that need a simple way to track implementation tasks

## 5. Scope

The project is intentionally small. The goal is a complete enterprise-style implementation, not a feature-rich product.

### In Scope

- User management
- Project management
- Ticket management
- Ticket comments
- Ticket labels
- Ticket status changes
- Ticket status history
- REST API
- Swagger/OpenAPI
- Simple web GUI
- Relational database with ORM
- Unit, integration, and E2E tests
- Docker
- CI workflow
- Release workflow
- Cloud deployment
- AI-assisted development documentation

### Out of Scope

- Login/authentication
- Role-based access control
- Email notifications
- File uploads
- Advanced search
- Real-time collaboration
- Mobile app
- Complex frontend framework
- Production-grade security hardening

## 6. Main User Journey

1. A user is created.
2. A project is created and assigned to an owner.
3. A ticket is created inside the project.
4. The ticket is assigned to a user.
5. A label is attached to the ticket.
6. The ticket status is changed from `OPEN` to `IN_PROGRESS`.
7. A comment is added.
8. The ticket status history shows the change.

## 7. Entities

The domain model contains at least six entities:

1. User
2. Project
3. Ticket
4. Comment
5. Label
6. TicketStatusHistory

## 8. Application Services

The required business use cases are implemented as services:

### CreateTicketService

Creates a ticket for an existing project.

Rules:

- Title must not be empty.
- Project must exist.
- Assignee is optional.
- Initial ticket status is `OPEN`.
- A status history entry is created.

### ChangeTicketStatusService

Changes a ticket's workflow status.

Rules:

- Ticket must exist.
- New status must be valid.
- Every change creates a history entry.
- A ticket in `DONE` status cannot be moved back to `OPEN`.

### AddCommentService

Adds a comment to a ticket.

Rules:

- Ticket must exist.
- Author must exist.
- Body must not be empty.

## 9. API Requirements

Minimum REST endpoints:

```text
GET    /health

POST   /users
GET    /users

POST   /projects
GET    /projects
GET    /projects/{project_id}

POST   /tickets
GET    /tickets
GET    /tickets/{ticket_id}
PATCH  /tickets/{ticket_id}/status

POST   /tickets/{ticket_id}/comments
GET    /tickets/{ticket_id}/comments

POST   /labels
GET    /labels
```

Swagger/OpenAPI must be available through FastAPI at:

```text
/docs
```

## 10. Web GUI Requirements

The GUI may be simple. It must be functionally connected to the API.

Minimum GUI capabilities:

- Show projects
- Show tickets
- Create ticket
- Change ticket status
- Add comment
- Show ticket details

## 11. Testing Requirements

The project must include:

- Unit tests
- Integration tests
- E2E tests

See `docs/testing-strategy.md`.

## 12. CI/CD Requirements

The project must include:

- CI workflow on push and pull request
- Release workflow
- Docker image/build
- Cloud deployment

See `docs/deployment.md`.

## 13. Documentation Requirements

The repository must include:

- Structured README
- AGENTS.md or comparable agent documentation
- Architecture documentation
- Domain model documentation
- Testing strategy
- Deployment documentation
- AI usage log
- Evidence screenshots

## 14. AI-assisted Development Requirements

AI tools are used as assistants, not as uncontrolled authors.

Required practices:

- Work from written specs.
- Use Codex only for narrow tasks.
- Log AI usage.
- Review generated code manually.
- Validate through tests and CI.
- Document mistakes, corrections, and lessons learned.
