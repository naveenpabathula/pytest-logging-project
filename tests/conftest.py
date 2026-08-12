import pytest

@pytest.fixture
def user():
    print("CREATING USER")
    return {
        "name": "Naveen",
        "age": 28,
    }