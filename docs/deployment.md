# Deployment

## Goal

Deploy IssueFlow as a working web application with a relational database, a reproducible container image, and documented CI/CD steps.

## Local Development

### FastAPI directly

From the repository root:

```bash
cd backend
uvicorn app.main:app --reload
```

Expected local URLs:

- `http://127.0.0.1:8000/`
- `http://127.0.0.1:8000/docs`
- `http://127.0.0.1:8000/health`

### Docker Compose

From the repository root:

```bash
docker compose up --build
```

Compose starts two services:

- `backend` for the FastAPI app
- `postgres` for PostgreSQL data

The backend container reads `DATABASE_URL` and connects to the Compose PostgreSQL service. The default local database credentials are intentionally simple and only for development:

```text
POSTGRES_DB=issueflow
POSTGRES_USER=issueflow
POSTGRES_PASSWORD=issueflow
```

The app is then available at the same URLs listed above on port `8000`.

## Docker Image

The repository includes a production-oriented `Dockerfile` that:

- uses an official Python base image
- installs the backend package from `backend/pyproject.toml`
- copies the backend application code
- exposes port `8000`
- runs Uvicorn bound to `0.0.0.0`
- uses `${PORT:-8000}` so Render or other platforms can override the port

## Required Environment Variables

The application currently reads:

```text
DATABASE_URL=<PostgreSQL or SQLite connection string>
```

For deployment on Render, set `DATABASE_URL` from the Render PostgreSQL connection string and set:

```text
ENVIRONMENT=production
```

`CORS_ORIGINS` is reserved for future deployment configuration and is documented in `.env.example`, but it is not currently used by the backend code.

## Render Deployment

Recommended Render setup:

- Render Web Service for the FastAPI app
- Render PostgreSQL for the database
- GitHub repository connection for source deployment

Deployment flow:

```text
Browser -> Render Web Service -> FastAPI app -> SQLAlchemy -> Render PostgreSQL
```

Render environment variables:

- `DATABASE_URL` from the Render PostgreSQL service
- `ENVIRONMENT=production`

If you choose the GitHub Actions deploy-hook workflow, add this repository secret:

- `RENDER_DEPLOY_HOOK_URL`

### Live Render URL

The deployed application is live at:

- [https://issueflow-g7jg.onrender.com/](https://issueflow-g7jg.onrender.com/)

Manually verified deployed endpoints:

- [https://issueflow-g7jg.onrender.com/](https://issueflow-g7jg.onrender.com/)
- [https://issueflow-g7jg.onrender.com/docs](https://issueflow-g7jg.onrender.com/docs)
- [https://issueflow-g7jg.onrender.com/health](https://issueflow-g7jg.onrender.com/health)
- [https://issueflow-g7jg.onrender.com/tickets](https://issueflow-g7jg.onrender.com/tickets)

The deployed GUI, Swagger/OpenAPI page, health endpoint, and tickets endpoint were manually checked on Render, and the GUI was verified to create a user, project, and ticket.

## GitHub Actions Workflows

### CI

File: `.github/workflows/ci.yml`

Runs on push and pull requests to `main`. It installs backend dependencies from the `backend` directory and runs:

- `ruff check .`
- `pytest`

### Release

File: `.github/workflows/release.yml`

Runs on tags matching `v*`. It repeats the quality checks, builds the Docker image, and creates a GitHub Release.

### Deploy

File: `.github/workflows/deploy.yml`

Runs on pushes to `main` and manual dispatch. If `RENDER_DEPLOY_HOOK_URL` is configured, the workflow triggers the Render deploy hook. If the secret is missing, the workflow prints a clear message and exits successfully without failing.

## Creating a Release Tag

Example:

```bash
git tag v1.0.0
git push origin v1.0.0
```

## Evidence Screenshots

Store screenshots and other proof artefacts in:

```text
docs/evidence/
```

Suggested evidence files:

- `05-pytest-passing.png`
- `06-github-actions-ci-green.png`
- `08-render-service.png`
- `09-deployed-app.png`
- `deployed-swagger.png`
- `docker-compose-up.png`
- `github-release.png`

The human developer should place the final Render and GitHub screenshots in `docs/evidence/` using the names above where possible.

## Presentation Notes

In the presentation, explain:

- why Render was chosen
- how PostgreSQL is used in local Docker and deployment
- how Docker supports reproducibility
- how CI verifies changes before deployment
- how the GitHub Release and Render deployment prove the app is ready and running
