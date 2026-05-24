# AI Usage Log

This document records how AI tools were used during the project. It supports the assessment category **AI-assisted Development & Tooling**.

## AI Tools Used

| Tool | Purpose |
|---|---|
| ChatGPT | Planning, architecture, documentation drafts, review, Codex prompt design |
| Codex | Controlled code generation and mechanical implementation tasks |
| PyCharm | Main IDE for human review, editing, running tests, and debugging |

## Human-in-the-Loop Rules

AI output is not accepted automatically. Each generated change must be reviewed for:

- architectural consistency
- correctness
- test coverage
- readability
- unnecessary complexity
- security/secrets
- alignment with project specification

## Log Entries

## Entry 001 — Project planning and scope definition

**Tool:** ChatGPT  
**Date:** TODO  
**Goal:** Define a feasible capstone project with the fastest path to fulfilling the rubric.  
**Result:** Chose `IssueFlow`, a minimal issue tracker with 6 entities and 3 services.  
**Human review:** Accepted because it naturally satisfies the required domain model, REST API, GUI, testing, CI/CD, and deployment requirements.  
**Follow-up:** Create specification and AGENTS.md before coding.

## Entry 002 — Assessment strategy

**Tool:** ChatGPT  
**Date:** TODO  
**Goal:** Align project plan with the assessment rubric.  
**Result:** Decided to make AI-assisted development, documentation, testing, CI/CD, and evidence screenshots highly visible because these categories carry most of the weight.  
**Human review:** Accepted.  
**Follow-up:** Add rubric mapping and evidence checklist.

## Entry 003 — Initial specification files

**Tool:** ChatGPT  
**Date:** TODO  
**Goal:** Generate first project documentation files.  
**Result:** Created README, AGENTS.md, project specification, domain model, architecture, decisions, testing strategy, deployment plan, and Codex prompt.  
**Human review:** TODO  
**Follow-up:** Paste files into the local repository.

## Entry 004 — Backend skeleton generation

**Tool:** Codex  
**Date:** TODO  
**Prompt file:** `docs/prompts/codex-prompt-001-bootstrap.md`  
**Goal:** Create backend skeleton and initial tests.  
**Result:** TODO  
**Files changed:** TODO  
**Tests run:** TODO  
**Human review:** TODO  
**Corrections made:** TODO

## Entry 005 — Domain and application services

**Tool:** Codex  
**Date:** TODO  
**Goal:** Implement domain entities and core application services.  
**Result:** TODO  
**Files changed:** TODO  
**Tests run:** TODO  
**Human review:** TODO  
**Corrections made:** TODO

## Entry 006 — API and Swagger

**Tool:** Codex / ChatGPT  
**Date:** TODO  
**Goal:** Implement FastAPI routes and verify Swagger/OpenAPI.  
**Result:** TODO  
**Files changed:** TODO  
**Tests run:** TODO  
**Human review:** TODO  
**Corrections made:** TODO

## Entry 007 — Testing and quality assurance

**Tool:** Codex / ChatGPT  
**Date:** TODO  
**Goal:** Add unit, integration, and E2E tests.  
**Result:** TODO  
**Files changed:** TODO  
**Tests run:** TODO  
**Human review:** TODO  
**Corrections made:** TODO

## Entry 008 — CI/CD and deployment

**Tool:** Codex / ChatGPT  
**Date:** TODO  
**Goal:** Add GitHub Actions, Docker, release workflow, and Render deployment configuration.  
**Result:** TODO  
**Files changed:** TODO  
**Tests run:** TODO  
**Human review:** TODO  
**Corrections made:** TODO

## Entry 009 — Final review and presentation preparation

**Tool:** ChatGPT  
**Date:** TODO  
**Goal:** Review README, architecture, evidence screenshots, and presentation structure.  
**Result:** TODO  
**Human review:** TODO  
**Follow-up:** Final hand-in.

## Entry 010 - Initial backend skeleton

**Tool:** Codex  
**Date:** 2026-05-24  
**Goal:** Create the initial FastAPI backend skeleton, health endpoint, and first integration test.  
**Result:** Added the backend package structure, `GET /health`, and a passing integration test scaffold.  
**Human review:** Required before acceptance; the generated code must still be reviewed and tested by the human developer.  
**Follow-up:** Expand the backend carefully in later steps without changing the architecture.

## Entry 011 - Domain model and first application services

**Tool:** Codex  
**Date:** 2026-05-24  
**Goal:** Implement the framework-independent domain entities, repository ports, three application services, and unit tests.  
**Generated files:** `backend/app/domain/enums.py`, `backend/app/domain/errors.py`, `backend/app/domain/entities.py`, `backend/app/application/ports/repositories.py`, `backend/app/application/services/create_ticket.py`, `backend/app/application/services/change_ticket_status.py`, `backend/app/application/services/add_comment.py`, `backend/tests/unit/test_create_ticket_service.py`, `backend/tests/unit/test_change_ticket_status_service.py`, `backend/tests/unit/test_add_comment_service.py`  
**Result:** Added UUID-based domain entities, repository protocol interfaces, the `CreateTicketService`, `ChangeTicketStatusService`, and `AddCommentService`, plus in-memory unit tests.  
**Tests run:** `cd backend && pytest`; `cd backend && ruff check .`  
**Tests passed:** Yes, both commands passed.  
**Human review:** Required before acceptance; the generated code must still be reviewed and tested by the human developer.  

## Entry 012 - Persistence layer and REST API

**Tool:** Codex  
**Date:** 2026-05-24  
**Goal:** Add SQLAlchemy persistence, repository implementations, FastAPI routes, Pydantic schemas, error mapping, and integration tests.  
**Generated/changed files:** `backend/pyproject.toml`, `backend/app/infrastructure/database/__init__.py`, `backend/app/infrastructure/database/session.py`, `backend/app/infrastructure/database/models.py`, `backend/app/infrastructure/database/repositories.py`, `backend/app/interfaces/api/dependencies.py`, `backend/app/interfaces/api/schemas.py`, `backend/app/interfaces/api/routes/users.py`, `backend/app/interfaces/api/routes/projects.py`, `backend/app/interfaces/api/routes/tickets.py`, `backend/app/interfaces/api/routes/labels.py`, `backend/app/main.py`, `backend/tests/integration/conftest.py`, `backend/tests/integration/test_health.py`, `backend/tests/integration/test_users_api.py`, `backend/tests/integration/test_projects_api.py`, `backend/tests/integration/test_tickets_api.py`, `backend/tests/integration/test_labels_api.py`  
**Tests run:** `cd backend && pytest`; `cd backend && ruff check .`  
**Tests passed:** Yes, both commands passed.  
**Human review:** Required before acceptance; the generated code must still be reviewed and tested by the human developer.  

## Entry 013 - FastAPI-served web GUI and E2E workflow

**Tool:** Codex  
**Date:** 2026-05-24  
**Goal:** Add a minimal FastAPI-served web GUI and an API-level E2E workflow test.  
**Generated/changed files:** `backend/pyproject.toml`, `backend/app/main.py`, `backend/app/interfaces/web/__init__.py`, `backend/app/interfaces/web/routes.py`, `backend/app/interfaces/web/static/app.js`, `backend/app/interfaces/web/static/styles.css`, `backend/app/interfaces/web/templates/index.html`, `backend/tests/conftest.py`, `backend/tests/e2e/__init__.py`, `backend/tests/e2e/test_issueflow_workflow.py`, `backend/tests/integration/test_web_gui.py`  
**Tests run:** `cd backend && pytest`; `cd backend && ruff check .`  
**Tests passed:** Yes, both commands passed.  
**Human review:** Required before acceptance; the generated code must still be reviewed and tested by the human developer.  

## Entry 014 - Web GUI null-element fix

**Tool:** Codex  
**Date:** 2026-05-24  
**Goal:** Fix a browser-found JavaScript null-element error so the web GUI loads safely on first render.  
**Generated/changed files:** `backend/app/interfaces/web/templates/index.html`, `backend/app/interfaces/web/static/app.js`, `backend/tests/integration/test_web_gui.py`  
**Tests run:** `cd backend && pytest`; `cd backend && ruff check .`  
**Tests passed:** Yes, both commands passed.  
**Human review:** Required before acceptance; the generated code must still be reviewed and tested by the human developer.  

## Entry 015 - Web GUI ticket list rendering fix

**Tool:** Codex  
**Date:** 2026-05-24  
**Goal:** Fix a manual browser-testing finding where tickets existed in the API but did not render correctly in the GUI ticket list.  
**Generated/changed files:** `backend/app/interfaces/web/templates/index.html`, `backend/app/interfaces/web/static/app.js`, `backend/app/interfaces/web/static/styles.css`, `backend/tests/integration/test_web_gui.py`  
**Tests run:** `cd backend && pytest`; `cd backend && ruff check .`  
**Tests passed:** Yes, both commands passed.  
**Human review:** Required before acceptance; the generated code must still be reviewed and tested by the human developer.  

## Entry 016 - Docker support and GitHub Actions workflows

**Tool:** Codex  
**Date:** 2026-05-24  
**Goal:** Add Docker packaging, Docker Compose, GitHub Actions CI/release/deploy workflows, and deployment documentation.  
**Generated/changed files:** `Dockerfile`, `.dockerignore`, `docker-compose.yml`, `.env.example`, `.github/workflows/ci.yml`, `.github/workflows/release.yml`, `.github/workflows/deploy.yml`, `docs/deployment.md`, `docs/decisions.md`  
**Tests run:** `cd backend && pytest`; `cd backend && ruff check .`; `docker build -t issueflow-api .`; `docker compose config`  
**Tests passed:** Yes, the backend tests and Ruff passed. Docker CLI checks could not run because `docker` is not installed in this environment.  
**Docker validation:** Not run successfully in this environment because the Docker CLI is unavailable.  
**Human review:** Required before acceptance; the generated code must still be reviewed and tested by the human developer.  

## Entry 017 - Final Render deployment verification and documentation update

**Tool:** Codex  
**Date:** 2026-05-24  
**Goal:** Record the live Render deployment URL and the manually verified deployed endpoints in the final documentation.  
**Generated/changed files:** `README.md`, `docs/deployment.md`, `docs/evidence/README.md`, `docs/rubric-mapping.md`, `docs/ai-usage-log.md`  
**Result:** Added the live Render URL, verified endpoint links, and the evidence checklist so the repository documentation matches the deployed app.  
**Verification:** Human-led Render setup was completed and the deployed app was manually verified at `/`, `/docs`, `/health`, and `/tickets`.  
**Secrets:** No secrets were documented or added.  
**Human review:** Completed before acceptance.  
