# Testing Strategy

## Goal

The project must visibly include unit tests, integration tests, and E2E tests. Tests are used as quality gates for human-written and AI-generated code.

## Test Categories

## 1. Unit Tests

Location:

```text
backend/tests/unit/
```

Purpose:

- Test pure domain rules.
- Test application service behavior using fake/in-memory repositories.
- Avoid real HTTP and real database where possible.

Minimum unit tests:

```text
test_create_ticket_requires_title
test_create_ticket_starts_as_open
test_done_ticket_cannot_return_to_open
test_change_ticket_status_creates_history
test_add_comment_requires_body
```

## 2. Integration Tests

Location:

```text
backend/tests/integration/
```

Purpose:

- Test FastAPI routes.
- Test API + service + repository + database integration.
- Use a test database.

Minimum integration tests:

```text
test_health_endpoint
test_create_user_endpoint
test_create_project_endpoint
test_create_ticket_endpoint
test_change_ticket_status_endpoint
test_add_comment_endpoint
```

## 3. E2E Tests

Location:

```text
backend/tests/e2e/
```

Purpose:

- Test one complete user workflow from the outside through the API.
- Cover multiple endpoints and business operations.

Minimum E2E workflow:

```text
1. Create user
2. Create project
3. Create ticket
4. Change ticket status
5. Add comment
6. Fetch ticket detail
7. Assert final state
```

Browser E2E with Playwright is optional. API-level E2E is acceptable for the minimal version because it covers the complete backend workflow.

## Running Tests

Expected command:

```bash
cd backend
pytest
```

Expected command with coverage:

```bash
cd backend
pytest --cov=app
```

## Quality Checks

Expected command:

```bash
cd backend
ruff check .
```

## CI Quality Gate

The GitHub Actions CI workflow should run:

```text
1. Install dependencies
2. Run ruff
3. Run pytest
```

## Evidence Screenshots

Save screenshots in:

```text
docs/evidence/
```

Required screenshots:

```text
05-pytest-passing.png
06-github-actions-ci-green.png
```

Optional screenshots:

```text
pytest-coverage.png
integration-test-output.png
e2e-test-output.png
```

## AI-generated Code Validation

For every significant Codex-generated change:

1. Review files manually.
2. Run tests locally.
3. Fix architecture violations.
4. Push to GitHub.
5. Let CI verify the result.
6. Record the interaction in `docs/ai-usage-log.md`.
