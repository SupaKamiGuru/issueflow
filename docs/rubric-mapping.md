# Rubric Mapping

This document maps the project work to the assessment rubric.

## 1. AI-assisted Development & Tooling â€” 40%

Evidence:

- `AGENTS.md`
- `docs/project-spec.md`
- `docs/architecture.md`
- `docs/ai-usage-log.md`
- `docs/prompts/`
- documented use of ChatGPT and Codex
- human review checklist
- tests and CI as validation of AI-generated code

Planned presentation points:

- AI was used for planning, specification, controlled implementation, and review.
- Codex was not used blindly.
- Every major AI-generated change was checked against tests and architecture rules.
- AGENTS.md controlled how the coding agent was allowed to work.

## 2. Testing & QualitÃ¤tssicherung â€” 15%

Evidence:

- `backend/tests/unit/`
- `backend/tests/integration/`
- `backend/tests/e2e/`
- pytest output screenshot
- GitHub Actions screenshot

Planned presentation points:

- Unit tests verify domain/application rules.
- Integration tests verify API + database behavior.
- E2E test verifies a full workflow.
- Tests are used as safety net for AI-assisted coding.

## 3. CI / Release / CD & Deployment â€” 15%

Evidence:

- `.github/workflows/ci.yml`
- `.github/workflows/release.yml`
- `Dockerfile`
- `docker-compose.yml`
- GitHub Actions CI passed
- GitHub release `v1.0.0` exists
- Render deployment is live
- deployed app URL: `https://issueflow-g7jg.onrender.com/`
- Render deployment screenshots
- GitHub release screenshot

Planned presentation points:

- CI runs on push/PR.
- Release workflow runs on tags.
- Docker supports reproducibility.
- Render hosts the deployed app and PostgreSQL database.

## 4. Dokumentation & PrÃ¤sentation â€” 15%

Evidence:

- Structured `README.md`
- docs folder
- screenshots in `docs/evidence/`
- architecture explanation
- decision log
- deployment documentation
- presentation slides

Planned presentation points:

- Documentation makes the project easy to evaluate.
- Architecture and tooling decisions are explicitly documented.
- Reflection explains what worked and what did not.

## 5. Problem & Use Case â€” 5%

Evidence:

- `docs/project-spec.md`
- README use case section
- deployed demo workflow

Planned presentation points:

- Small teams need lightweight issue tracking.
- The app implements a minimal but meaningful workflow.

## 6. Architektur & Design â€” 5%

Evidence:

- `docs/architecture.md`
- backend folder structure
- separated domain/application/interfaces/infrastructure layers

Planned presentation points:

- Business logic is separated from FastAPI and SQLAlchemy.
- Dependencies point inward.
- Services implement use cases.

## 7. Business-Logik & DomÃ¤nenmodell â€” 5%

Evidence:

- six entities
- at least three services
- SQLAlchemy ORM model
- tests for business rules

Planned presentation points:

- The model contains more than five entities.
- Services implement meaningful use cases.
- ORM keeps domain data persistent in a relational database.
