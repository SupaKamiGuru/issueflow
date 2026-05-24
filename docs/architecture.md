# Architecture

## Architecture Style

IssueFlow follows a clean enterprise-style architecture with separated layers:

```text
Domain
Application
Interfaces
Infrastructure
```

The goal is to separate business logic from framework and database code.

## Dependency Direction

Dependencies should point inward:

```text
Interfaces      -> Application -> Domain
Infrastructure  -> Application -> Domain
```

The domain layer must not depend on FastAPI, SQLAlchemy, HTTP, or database sessions.

## Layer Responsibilities

## 1. Domain Layer

Location:

```text
backend/app/domain/
```

Responsibilities:

- Business entities
- Enums
- Domain validation
- Business rules that do not need external systems
- Domain-specific errors

Example files:

```text
entities.py
enums.py
errors.py
```

The domain layer must be pure Python.

## 2. Application Layer

Location:

```text
backend/app/application/
```

Responsibilities:

- Use case services
- Commands/input objects
- Repository interfaces/ports
- Application-level orchestration

Example files:

```text
services/create_ticket.py
services/change_ticket_status.py
services/add_comment.py
ports/repositories.py
```

The application layer coordinates domain behavior and persistence through repository ports.

## 3. Interfaces Layer

Location:

```text
backend/app/interfaces/
```

Responsibilities:

- FastAPI app and routes
- Pydantic schemas
- HTTP request/response mapping
- Simple web GUI

Example files:

```text
api/routes/tickets.py
api/routes/projects.py
api/routes/users.py
api/schemas.py
web/static/app.js
web/templates/index.html
```

Routes should be thin. They should validate input, call application services, and return responses.

## 4. Infrastructure Layer

Location:

```text
backend/app/infrastructure/
```

Responsibilities:

- SQLAlchemy ORM models
- Database session setup
- Repository implementations
- Database initialization
- External technical services

Example files:

```text
database/models.py
database/session.py
database/repositories.py
```

## Planned Backend Structure

```text
backend/
  app/
    domain/
      __init__.py
      entities.py
      enums.py
      errors.py
    application/
      __init__.py
      services/
        __init__.py
        create_ticket.py
        change_ticket_status.py
        add_comment.py
      ports/
        __init__.py
        repositories.py
    infrastructure/
      __init__.py
      database/
        __init__.py
        models.py
        session.py
        repositories.py
    interfaces/
      __init__.py
      api/
        __init__.py
        schemas.py
        routes/
          __init__.py
          health.py
          users.py
          projects.py
          tickets.py
          labels.py
      web/
        static/
          app.js
          styles.css
        templates/
          index.html
    main.py
  tests/
    unit/
    integration/
    e2e/
  pyproject.toml
```

## Why This Architecture Was Chosen

This architecture was chosen because:

- It is simple enough for a small capstone project.
- It demonstrates enterprise-grade separation of concerns.
- It keeps business logic testable.
- It makes AI-generated code easier to review.
- It prevents framework code from swallowing the whole application.
- It maps well to the module requirement for clean architecture and separation between business logic and framework code.

## Architecture Decisions

### Decision: Simple web frontend instead of React

A simple HTML/CSS/JavaScript frontend served by FastAPI is used to reduce deployment complexity. The capstone requires a functional web GUI, not a complex frontend framework. This approach keeps the focus on architecture, tests, CI/CD, AI-assisted development, and deployment.

### Decision: SQLAlchemy ORM

SQLAlchemy is used because it is a standard Python ORM, works with PostgreSQL, and can also use SQLite during local testing.

### Decision: PostgreSQL for deployment

PostgreSQL is used in Docker/deployment to satisfy the relational database requirement with an enterprise-grade database.

### Decision: SQLite may be used for fast local tests

SQLite may be used in tests for speed. The production and Docker configuration should use PostgreSQL.

## Anti-Patterns to Avoid

Avoid:

- Putting business rules directly in FastAPI routes
- Letting SQLAlchemy models become the only domain model
- Creating one huge `main.py`
- Skipping tests because the app is small
- Allowing Codex to rewrite the architecture
- Hard-coding database credentials
