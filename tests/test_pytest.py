import pytest

def test_login_user():
    print('Hello')

@pytest.mark.smoke
class TestLogin:
    def test_1(self):
        print('Hello')

    def test_2(self):
        print('Hello')

    def test_3(self):
        assert 2 + 2 == 4

@pytest.mark.regression
def test_succsesfull_result():
    assert 1 + 1 == 3

@pytest.mark.smoke
def test_negative_result():
    assert 1 < 2

@pytest.mark.regression
def test_case():
    assert 2 * 2 == 4
