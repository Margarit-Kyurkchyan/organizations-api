import os
import sys

import pytest
from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

# Disable migrations in tests; use a test API key
os.environ.setdefault("MIGRATE_ON_START", "false")
os.environ.setdefault("API_KEY", "test-key")

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

# Import app AFTER env is set so lifespan sees MIGRATE_ON_START=false
from app.main import app
from app.api.deps import get_session
from app.core.database import Base
from fastapi.testclient import TestClient

# --- Per-test engine: isolated in-memory DB that persists across connections in the test
@pytest.fixture()
def engine():
    eng = create_engine(
        "sqlite+pysqlite:///:memory:",
        future=True,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    try:
        yield eng
    finally:
        eng.dispose()

# --- Fresh schema + session per test
@pytest.fixture()
def db_session(engine) -> Generator:
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)

# --- Override the app's DB dependency so routes use our per-test session
@pytest.fixture(autouse=True)
def override_session_dep(db_session):
    def _get_session():
        try:
            yield db_session
        finally:
            pass
    app.dependency_overrides[get_session] = _get_session
    yield
    app.dependency_overrides.clear()


@pytest.fixture()
def client() -> Generator[TestClient, None, None]:
    with TestClient(app) as c:
        yield c

@pytest.fixture()
def api_headers():
    return {"X-API-Key": os.environ["API_KEY"]}
