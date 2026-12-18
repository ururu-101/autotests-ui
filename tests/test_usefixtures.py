import pytest

@pytest.fixture
def clear_books_database():
    print('Удаляем все данные из базы данных')

@pytest.fixture
def fill_books_database():
    print('Заполняем базу данных книгами')


@pytest.mark.usefixtures('fill_books_database', 'clear_books_database')
def test_read_books_in_library( ):
    print('Reading books')


@pytest.mark.usefixtures('fill_books_database', 'clear_books_database')
class TestLibrary:
    def test_read_book_in_library(self):
        print('Hello')


    def test_delete_book_in_library(self):
        print('Hello')