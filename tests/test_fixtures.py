import pytest

@pytest.fixture(autouse=True)
def send_analytics_data():
    print('[AUTOSAVE] Отправляем данные в аналитику')

@pytest.fixture(scope='session')
def settings():
    print('[SESSION] Инициализируем настройки автотестов')

@pytest.fixture(scope='class')
def user():
    print('[CLASS] Создаем данные пользователя один раз на тестовый класс')

@pytest.fixture(scope='function')
def browser():
    print('[FUNCTION] Открываем браузер на каждый автотест')


class TestUSerFlow:
    def test_user_can_login(self, settings,user,  browser):
        ...

    def test_user_can_create_course(self, settings,user,  browser):
        ...


class TestAccountFlow:
    def test_user_account_1(self, settings,user,  browser):
        ...
    def test_user_account_2(self, settings,user,  browser):
            ...
        