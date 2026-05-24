from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from app.domain.errors import (
    DomainError,
    InvalidStatusTransitionError,
    NotFoundError,
    ValidationError,
)
from app.infrastructure.database.session import (
    Settings,
    create_db_and_tables,
    get_session_factory,
    get_settings,
)
from app.interfaces.api.routes.health import router as health_router
from app.interfaces.api.routes.labels import router as labels_router
from app.interfaces.api.routes.projects import router as projects_router
from app.interfaces.api.routes.tickets import router as tickets_router
from app.interfaces.api.routes.users import router as users_router
from app.interfaces.web.routes import router as web_router

STATIC_DIR = Path(__file__).resolve().parent / "interfaces" / "web" / "static"


def _register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(NotFoundError)
    async def not_found_handler(_: Request, exc: NotFoundError) -> JSONResponse:
        return JSONResponse(status_code=404, content={"detail": str(exc)})

    @app.exception_handler(ValidationError)
    async def validation_handler(_: Request, exc: ValidationError) -> JSONResponse:
        return JSONResponse(status_code=400, content={"detail": str(exc)})

    @app.exception_handler(InvalidStatusTransitionError)
    async def status_transition_handler(
        _: Request,
        exc: InvalidStatusTransitionError,
    ) -> JSONResponse:
        return JSONResponse(status_code=400, content={"detail": str(exc)})

    @app.exception_handler(DomainError)
    async def domain_handler(_: Request, exc: DomainError) -> JSONResponse:
        return JSONResponse(status_code=400, content={"detail": str(exc)})


def create_app(settings: Settings | None = None) -> FastAPI:
    resolved_settings = settings or get_settings()

    @asynccontextmanager
    async def lifespan(_: FastAPI):
        create_db_and_tables(resolved_settings.database_url)
        yield

    app = FastAPI(title="IssueFlow API", lifespan=lifespan)
    app.state.session_factory = get_session_factory(resolved_settings.database_url)
    _register_exception_handlers(app)
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")
    app.include_router(health_router)
    app.include_router(web_router)
    app.include_router(users_router)
    app.include_router(projects_router)
    app.include_router(tickets_router)
    app.include_router(labels_router)
    return app


app = create_app()
