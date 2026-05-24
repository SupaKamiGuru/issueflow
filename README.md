# IssueFlow

IssueFlow is a minimal enterprise-style issue tracker for small software teams. The project is built as the capstone for the FHNW module **AI-assisted Software Development**.

The main goal is not to build a large product. The goal is to demonstrate a complete, well-documented, AI-assisted software development workflow: clear specification, clean architecture, controlled use of coding agents, tests, CI/CD, Docker, cloud deployment, and a concise presentation.

## Use Case

Small teams need a simple way to manage software issues across projects. IssueFlow allows users to create projects, create tickets, assign responsibility, move tickets through a workflow, add comments, and track status changes.

## Core Features

- Manage users
- Manage projects
- Create and list tickets
- Assign tickets to users
- Change ticket status
- Add comments to tickets
- Attach labels to tickets
- Track ticket status history
- Use the API through Swagger/OpenAPI
- Use a simple web GUI connected to the REST API

## Domain Model

IssueFlow uses six main entities:

1. `User`
2. `Project`
3. `Ticket`
4. `Comment`
5. `Label`
6. `TicketStatusHistory`

See [`docs/domain-model.md`](docs/domain-model.md).

## Main Use Cases / Application Services

The minimum required services are implemented as application-layer services:

1. `CreateTicketService`
2. `ChangeTicketStatusService`
3. `AddCommentService`

Optional supporting services may be added for project/user creation.

## Architecture

The project follows a clean enterprise-style architecture:

```text
Domain        -> business entities, enums, rules, domain errors
Application   -> use cases, services, repository ports
Interfaces    -> FastAPI routes, schemas, simple web GUI
Infrastructure-> SQLAlchemy models, database session, repository implementations
```

Business logic belongs in the `domain` and `application` layers. FastAPI routes should be thin adapters that call application services.

See [`docs/architecture.md`](docs/architecture.md).

## Planned Repository Structure

```text
issueflow/
  backend/
    app/
      domain/
      application/
      infrastructure/
      interfaces/
      main.py
    tests/
      unit/
      integration/
      e2e/
    pyproject.toml
  docs/
    evidence/
    prompts/
    architecture.md
    ai-usage-log.md
    decisions.md
    deployment.md
    domain-model.md
    project-spec.md
    rubric-mapping.md
    testing-strategy.md
  .github/
    workflows/
      ci.yml
      release.yml
  AGENTS.md
  Dockerfile
  docker-compose.yml
  README.md
```

## Technology Stack

- IDE: PyCharm
- Programming language: Python
- Backend: FastAPI
- ORM: SQLAlchemy
- Database: PostgreSQL for Docker/deployment, SQLite may be used for fast local tests
- API documentation: FastAPI Swagger/OpenAPI
- Tests: pytest
- Quality checks: ruff
- Web GUI: simple HTML/CSS/JavaScript served by FastAPI
- CI/CD: GitHub Actions
- Containerization: Docker
- Deployment: Render Web Service + Render PostgreSQL
- AI tools: ChatGPT for planning/specification/review, Codex for controlled implementation tasks

## Local Development

The exact commands will be updated once the backend skeleton exists.

Expected local workflow:

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
pytest
uvicorn app.main:app --reload
```

On macOS/Linux:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
uvicorn app.main:app --reload
```

## API Documentation

When running locally, Swagger/OpenAPI should be available at:

```text
http://127.0.0.1:8000/docs
```

## Testing Strategy

The project includes:

- Unit tests for domain and application logic
- Integration tests for API + database behavior
- E2E workflow tests covering a complete user journey

See [`docs/testing-strategy.md`](docs/testing-strategy.md).

## CI/CD and Deployment

The project will include:

- GitHub Actions CI workflow on push and pull request
- Release workflow triggered by version tags
- Docker image build
- Cloud deployment to Render

See [`docs/deployment.md`](docs/deployment.md).

## Live Deployment

The app is deployed on Render with PostgreSQL.

- GitHub repository: [https://github.com/SupaKamiGuru/issueflow](https://github.com/SupaKamiGuru/issueflow)
- Deployed app: [https://issueflow-g7jg.onrender.com/](https://issueflow-g7jg.onrender.com/)
- Swagger/OpenAPI: [https://issueflow-g7jg.onrender.com/docs](https://issueflow-g7jg.onrender.com/docs)
- Health check: [https://issueflow-g7jg.onrender.com/health](https://issueflow-g7jg.onrender.com/health)

## AI-assisted Development Process

AI tools are used intentionally and documented.

- ChatGPT is used for architecture planning, specification, documentation drafts, and review.
- Codex is used only for controlled implementation tasks based on existing specs.
- Human review is required before accepting generated code.
- Tests and CI are used as quality gates for AI-generated changes.

See [`AGENTS.md`](AGENTS.md) and [`docs/ai-usage-log.md`](docs/ai-usage-log.md).

## Evidence for Hand-in and Presentation

Screenshots and proof artefacts are stored in:

```text
docs/evidence/
```

Planned evidence:

- Swagger/OpenAPI screenshot
- Web GUI screenshot
- Passing pytest screenshot
- GitHub Actions green CI run
- GitHub release
- Render deployment
- Docker running locally
- AGENTS.md/spec-driven development evidence

See [`docs/evidence/README.md`](docs/evidence/README.md) for the current evidence checklist.

## Current Status

Initial specification and project planning.
