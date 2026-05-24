# Decision Log

This document records important technical and project decisions.

## Decision 001 — Project domain: Issue tracker

**Decision:** Build a small issue tracker called IssueFlow.

**Reasoning:** An issue tracker is simple, familiar, and naturally supports the required domain model, REST API, GUI, services, tests, and deployment. It is also close to the reference idea of an issue-based enterprise application.

**Alternatives considered:**

- Inventory/order system
- Booking/reservation system
- Equipment lending system
- Expense approval system

**Status:** Accepted

## Decision 002 — Backend framework: FastAPI

**Decision:** Use FastAPI for the backend.

**Reasoning:** FastAPI is fast to implement, provides automatic Swagger/OpenAPI documentation, works well with Pydantic, and is easy to test with pytest/httpx.

**Alternatives considered:**

- Flask
- Django
- Spring Boot

**Status:** Accepted

## Decision 003 — ORM: SQLAlchemy

**Decision:** Use SQLAlchemy.

**Reasoning:** SQLAlchemy is a standard Python ORM, supports PostgreSQL, and allows a clear infrastructure layer.

**Alternatives considered:**

- Django ORM
- raw SQL
- Tortoise ORM

**Status:** Accepted

## Decision 004 — Database: PostgreSQL for deployment

**Decision:** Use PostgreSQL for Docker and cloud deployment.

**Reasoning:** PostgreSQL is a relational enterprise-grade database and fits the capstone requirement for relational database with ORM. SQLite may be used for fast local tests.

**Alternatives considered:**

- SQLite only
- MySQL
- MariaDB

**Status:** Accepted

## Decision 005 — Frontend: simple HTML/CSS/JavaScript

**Decision:** Use a simple web GUI served by FastAPI.

**Reasoning:** This is faster and simpler than a separate React app. The capstone requires a functional web GUI, not a complex frontend. The saved time is better invested in tests, CI/CD, documentation, and presentation evidence.

**Alternatives considered:**

- React/Vite
- Vue
- Streamlit

**Status:** Accepted

## Decision 006 — AI tooling: ChatGPT + Codex

**Decision:** Use ChatGPT for planning, documentation, architecture review, and prompt creation; use Codex for controlled implementation tasks.

**Reasoning:** The assessment heavily weights AI-assisted development and tooling. A controlled approach with AGENTS.md, prompts, logs, and human review is stronger than uncontrolled code generation.

**Alternatives considered:**

- Use Codex for everything
- Use no coding agent
- Use only PyCharm autocomplete

**Status:** Accepted

## Decision 007 — Deployment: Render

**Decision:** Deploy backend and database on Render.

**Reasoning:** Render is directly suitable for a small FastAPI + PostgreSQL deployment and can be connected to GitHub. It is sufficient for the capstone demonstration.

**Alternatives considered:**

- Railway
- Fly.io
- Azure App Service
- Local-only deployment

**Status:** Accepted

## Decision 008 — Testing: pytest with unit, integration, and E2E categories

**Decision:** Use pytest for all backend tests and an API-level E2E workflow test.

**Reasoning:** pytest is simple, reliable, and quick to integrate into GitHub Actions. API-level E2E is sufficient for proving the full workflow across API, services, ORM, and database. Browser E2E may be added if time allows.

**Alternatives considered:**

- unittest
- Playwright-only E2E
- Cypress

**Status:** Accepted

## Decision 009 - SQLAlchemy persistence with isolated SQLite integration tests

**Decision:** Use SQLAlchemy ORM models and repository implementations for persistence, with a FastAPI app factory that creates the schema on startup and test-specific SQLite databases for integration tests.

**Reasoning:** This preserves clean architecture, keeps business logic outside the framework and database layers, and makes it easy to run the same code against local SQLite or deployed PostgreSQL while keeping tests isolated and reliable.

**Alternatives considered:**

- Raw SQL with manual mapping
- Global session state shared across the whole app
- ORM models used directly as domain entities

**Status:** Accepted

## Decision 010 - Docker-based packaging for local and deployment parity

**Decision:** Use a repository-root Dockerfile and Docker Compose setup for the backend and PostgreSQL.

**Reasoning:** Docker gives a reproducible runtime that matches local development with deployment closely enough for the capstone. Docker Compose keeps the setup simple while still showing the relational database requirement clearly.

**Alternatives considered:**

- Running everything directly on the host machine
- A multi-container setup with a separate frontend service
- A more complex orchestration tool

**Status:** Accepted

## Decision 011 - GitHub Actions for CI, release, and deployment orchestration

**Decision:** Use GitHub Actions workflows for continuous integration, release automation, and Render deployment triggering.

**Reasoning:** GitHub Actions is the simplest way to demonstrate CI/CD for the project. A CI workflow proves the code passes Ruff and pytest, a release workflow proves tagged versions can build a Docker image, and a deploy workflow makes the Render handoff visible without requiring secret credentials in the repository.

**Alternatives considered:**

- Manual-only deployment
- GitLab CI
- CircleCI
- No release workflow

**Status:** Accepted

## Decision 012 - Render web service, PostgreSQL, and deploy hook

**Decision:** Use Render for the hosted FastAPI service and Render PostgreSQL, with an optional deploy-hook trigger from GitHub Actions.

**Reasoning:** Render is well suited for a small FastAPI + PostgreSQL capstone and keeps deployment documentation straightforward. The deploy-hook workflow gives a clean CD evidence trail even if automatic GitHub deployment is also enabled in Render.

**Alternatives considered:**

- Fly.io
- Railway
- Azure App Service
- Self-hosted VPS deployment

**Status:** Accepted
