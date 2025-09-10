import pytest

@pytest.fixture(scope="session")
def test_client():
    from backend.app.main import app
    with app.test_client() as client:
        yield client

@pytest.fixture(scope="session")
def init_database():
    # Initialize the database for testing
    pass  # This file is intentionally left blank.