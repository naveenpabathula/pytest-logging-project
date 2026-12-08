from src.calculator import *


def test_one(user):
    print("\tTEST ONE")


# def test_get_user_name():
#     user = {
#         "name": "Naveen",
#         "age": 28
#     }
#
#     assert get_user_name(user) == "Naveen"

from src.user_service import get_user_name

def test_get_user_name():
    assert get_user_name(123) == "Naveen"
