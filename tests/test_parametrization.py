import pytest
from _pytest.fixtures import SubRequest


@pytest.mark.parametrize("number", [1, 2, 3, 4, -1212, 4343, -44, 0])
def test_numbers(number: int):
    print(f"Number {number}")


@pytest.mark.parametrize(
    "number, expected", [(1, 12), (10, 100), (222, 1), (-11, "121"), (5, 25)]
)
def test_several_numbers(number, expected):

    assert number**2 == expected


@pytest.mark.parametrize("os", ["windows", "linux", "macos", "debian"])
@pytest.mark.parametrize("browser", ["chromium", "firefox", "webkit"])
@pytest.mark.parametrize("number", ["1", "2", "3", "4", "234", "332"])
def test_multiplication_of_numbers(os: str, browser: str, number: str):
    print(f"GGG {os} - {browser} - {number}")


@pytest.fixture(params=["chromium", "firefox", "webkit"])
def browser(request):
    return request.param


def test_open_browser(browser: str):
    print(f"Running test on browser: {browser}")


class TestOperations:
    @pytest.mark.parametrize("user", ["Alice", "Zara"])
    @pytest.mark.parametrize("account", ["Debit", "Credit"])
    def test_user_with_operations(self, user: str, account: str):
        print(f"test_1 {user}")

    @pytest.mark.parametrize("user", ["Alice", "Zara"])
    def test_user_without_operations(self, user: str):
        print(f"test_2 {user}")


users = {
    "+700000000011": "Number Alex",
    "+700000000022": "Number Peter",
    "+700000000033": "Number Oleg",
}


@pytest.mark.parametrize(
    "phone_number",
    users.keys(),
    ids=lambda phone_number: f"{phone_number} -- {users[phone_number]}",
)
def test_identifiers(phone_number: str):
    print(phone_number)
