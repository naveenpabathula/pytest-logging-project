import pytest

from src.calculator import add, subtract, divide, is_even

def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(10, 3) == 7


def test_divide():
    assert divide(10, 2) == 5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

@pytest.mark.parametrize(
    "number, expected",
    [
        (2, True),
        (4, True),
        (10, True),
        (1, False),
        (3, False),
        (9, False)
    ]
)
def test_is_even(number, expected):
    assert is_even(number) == expected

def test_user_name(user):
    user["name"] = "John"
    assert user["name"] == "John"

def test_user_age(user):
    assert user["name"] == "Naveen"