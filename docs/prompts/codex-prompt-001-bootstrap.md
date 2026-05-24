# Codex Prompt 001 — Bootstrap Backend Skeleton

Use this prompt as the first controlled Codex task.

```text
You are working in the IssueFlow repository.

Read these files first:
- README.md
- AGENTS.md
- docs/project-spec.md
- docs/domain-model.md
- docs/architecture.md
- docs/testing-strategy.md

Task:
Create the initial FastAPI backend skeleton for IssueFlow.

Create this structure:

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

Implement only:
1. A minimal FastAPI app in backend/app/main.py.
2. A health endpoint GET /health returning {"status": "ok"}.
3. A minimal pyproject.toml with dependencies for FastAPI, uvicorn, SQLAlchemy, Pydantic, pytest, httpx, ruff.
4. A passing integration test for GET /health.
5. Empty placeholder files for the planned layers with short docstrings.

Constraints:
- Follow AGENTS.md.
- Do not implement the full domain model yet.
- Do not add authentication.
- Do not add a frontend framework.
- Do not put business logic in routes.
- Do not commit changes.
- After implementation, run:
  cd backend
  pytest
- Report changed files and test results.
```
