import pytest

@pytest.fixture(scope="session")
def database():
    print(f"\nCONNECT")
    yield "database"
    print("\nDISCONNECT")

@pytest.fixture
def user(database):
    print("\tCREATE USER")
    yield {"name": "Naveen"}
    print("\tDELETE USER")