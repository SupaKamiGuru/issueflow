from __future__ import annotations

from pathlib import Path
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient

from app.infrastructure.database.session import Settings
from app.main import create_app


@pytest.fixture
def client(tmp_path: Path) -> Generator[TestClient, None, None]:
    database_path = tmp_path / "issueflow-test.db"
    app = create_app(Settings(database_url=f"sqlite:///{database_path.as_posix()}"))
    with TestClient(app) as test_client:
        yield test_client

