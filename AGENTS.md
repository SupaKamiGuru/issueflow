# AGENTS.md

This file defines how AI coding agents may work in the IssueFlow repository.

It is part of the project's spec-driven and AI-assisted development process. All AI-generated changes must follow the rules below.

## Project Summary

IssueFlow is a minimal enterprise-style issue tracker. It demonstrates AI-assisted full-stack software development with clean architecture, testing, CI/CD, Docker, deployment, and documented human-in-the-loop review.

## Primary Goal

Build a small but complete capstone application that visibly satisfies the assessment criteria:

- AI-assisted development and tooling
- Unit, integration, and E2E tests
- CI, release workflow, Docker image, and cloud deployment
- Structured README and documentation
- Clear use case
- Clean architecture
- At least 5 entities and at least 2 application services

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- pytest
- ruff
- Docker
- GitHub Actions
- Render
- Simple HTML/CSS/JavaScript frontend served by FastAPI

## Architecture Rules

Use this architecture:

```text
backend/app/domain
backend/app/application
backend/app/interfaces
backend/app/infrastructure
```

### Domain Layer

Location:

```text
backend/app/domain/
```

Allowed:

- Entities
- Enums
- Domain validation
- Domain errors
- Pure business rules

Forbidden:

- FastAPI imports
- SQLAlchemy imports
- HTTP-specific logic
- Database session logic

### Application Layer

Location:

```text
backend/app/application/
```

Allowed:

- Use case services
- Command/input objects
- Repository port interfaces
- Application-level errors

Forbidden:

- FastAPI route definitions
- Direct SQLAlchemy session handling unless hidden behind repository interfaces
- HTML/frontend code

### Interfaces Layer

Location:

```text
backend/app/interfaces/
```

Allowed:

- FastAPI routes
- Pydantic request/response schemas
- Web GUI templates/static files
- Mapping between API schemas and application commands

Forbidden:

- Business rules that belong in services
- Direct complex database operations

### Infrastructure Layer

Location:

```text
backend/app/infrastructure/
```

Allowed:

- SQLAlchemy ORM models
- Database session configuration
- Repository implementations
- Database initialization

Forbidden:

- FastAPI route definitions
- Business rules that belong in domain/application

## Required Domain Entities

Implement at least these six entities:

1. User
2. Project
3. Ticket
4. Comment
5. Label
6. TicketStatusHistory

## Required Application Services

Implement at least these three services:

1. CreateTicketService
2. ChangeTicketStatusService
3. AddCommentService

## Business Rules

### Ticket Creation

- Ticket title must not be empty.
- Ticket must belong to an existing project.
- Ticket starts with status `OPEN`.
- Ticket can optionally be assigned to a user.
- Initial status must be added to ticket status history.

### Status Change

- Ticket status can be changed.
- Every status change creates a `TicketStatusHistory` entry.
- A ticket in `DONE` status must not be moved back to `OPEN`.

### Comment Creation

- Comment must belong to an existing ticket.
- Comment must have an existing author.
- Comment body must not be empty.

## Testing Rules

AI agents must add or update tests for meaningful behavior changes.

Required test categories:

```text
backend/tests/unit/
backend/tests/integration/
backend/tests/e2e/
```

Minimum tests:

- Unit test: creating a ticket requires a title.
- Unit test: a created ticket starts with status OPEN.
- Unit test: DONE tickets cannot return to OPEN.
- Unit test: comments require non-empty body.
- Integration test: health endpoint works.
- Integration test: user/project/ticket creation works through API.
- Integration test: ticket status can be changed through API.
- E2E test: complete workflow from user creation to ticket status change and comment creation.

## Quality Rules

Before proposing a task as complete, run when possible:

```bash
pytest
ruff check .
```

If the command cannot be run, explain why.

## Git Rules

- Work in small changes.
- Do not commit secrets.
- Do not include `.env` files.
- Do not include virtual environments.
- Do not include generated caches.
- Do not make large unrelated refactors.
- Do not rename project folders without explicit permission.

## Human Review Rules

AI-generated code must be reviewed by a human before it is considered accepted.

Review checklist:

- Does it follow the architecture?
- Are business rules in services/domain, not routes?
- Are tests added or updated?
- Does the code run locally?
- Does it avoid unnecessary complexity?
- Are names clear?
- Are secrets excluded?
- Is the README affected?

## Codex Task Format

When Codex is used, tasks should follow this pattern:

```text
Context:
You are working in the IssueFlow repository.

Read first:
- README.md
- AGENTS.md
- docs/project-spec.md
- docs/domain-model.md
- docs/architecture.md

Task:
[Specific small task]

Constraints:
- Follow the architecture rules in AGENTS.md.
- Do not add features beyond the specification.
- Add or update tests where relevant.
- Keep FastAPI routes thin.
- Do not commit changes.
- Report what files were changed and what tests were run.
```

## Prohibited Agent Behavior

Do not:

- Replace the architecture with a different one.
- Put all logic in FastAPI routes.
- Use a non-relational database.
- Remove tests to make CI pass.
- Hard-code secrets or database credentials.
- Add authentication unless explicitly requested.
- Add complex frontend frameworks unless explicitly requested.
- Generate fake screenshots or fake CI results.
- Claim tests passed without actually running them.

## Documentation Requirements

Every major technical decision should be added to:

```text
docs/decisions.md
```

Every meaningful AI interaction should be summarized in:

```text
docs/ai-usage-log.md
```
