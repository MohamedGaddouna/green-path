"""
Configuration for pytest
"""

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.database import Base


@pytest.fixture(scope="session")
def test_db():
    """Create test database."""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    yield SessionLocal()


@pytest.fixture
def client(test_db):
    """Create test client."""
    from fastapi.testclient import TestClient
    from app.main import app
    
    def override_get_db():
        yield test_db
    
    from app.core.database import get_db
    app.dependency_overrides[get_db] = override_get_db
    
    return TestClient(app)
