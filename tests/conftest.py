import os
import sys
from pathlib import Path
from contextlib import contextmanager

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "backend" / "src")
)

os.environ.update(
    DB_ADDR="localhost",
    DB_USER="postgres",
    DB_PASSWORD="postgres",
    DB_NAME="lab7_test",
    DB_PORT="5432",
)

from user_backend.__main__ import app
from user_backend.models.base import Base
from importlib import import_module
user_routes = import_module("user_backend.routers.user")
@pytest.fixture
def client(monkeypatch):
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine)

    @contextmanager
    def test_database():
        with session_factory() as session:
            try:
                yield session
                session.commit()
            except Exception:
                session.rollback()
                raise

    monkeypatch.setattr(user_routes, "Database", test_database)

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        Base.metadata.drop_all(engine)
        engine.dispose()
