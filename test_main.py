import pytest

from main import BooksCollector


# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_genre, который нам возвращает метод get_books_genre, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()
    @pytest.mark.parametrize(
        "name, expected_result",
        [
            ("Дюна", True),
            ("", False),
            ("А" * 41, False),
        ],
    )
    # Проверка добавления книги с разной длиной названия.
    def test_add_new_book_with_different_names(self, name, expected_result):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert (name in collector.get_books_genre()) is expected_result

    # Проверка на дубликаты.
    def test_add_new_book_duplicate(self):
        collector = BooksCollector()
        collector.add_new_book("Дюна")
        collector.add_new_book("Дюна")
        assert len(collector.get_books_genre()) == 1

    # Проверка, что у новой книги жанр по умолчанию пустая строка.
    def test_add_new_book_default_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Дюна")
        assert collector.get_book_genre("Дюна") == ""

    @pytest.mark.parametrize(
        "genre, expected",
        [
            ("Фантастика", "Фантастика"),
            ("Биография", ""),
        ],
    )
    # Проверка установки жанра для книги.
    def test_set_book_genre(self, genre, expected):
        collector = BooksCollector()
        collector.add_new_book("Дюна")
        collector.set_book_genre("Дюна", genre)
        assert collector.get_book_genre("Дюна") == expected

    # Проверка, что метод возвращает только книги указанного жанра.
    def test_get_books_with_specific_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Дюна")
        collector.add_new_book("Оно")
        collector.set_book_genre("Дюна", "Фантастика")
        collector.set_book_genre("Оно", "Ужасы")
        fantasy_books = collector.get_books_with_specific_genre("Фантастика")
        assert fantasy_books == ["Дюна"]

    # Проверка, что метод возвращает словарь "книга -> жанр" с текущими данными.
    def test_get_books_genre_dict(self):
        collector = BooksCollector()
        collector.add_new_book("Дюна")
        collector.add_new_book("Оно")
        collector.set_book_genre("Дюна", "Фантастика")
        assert collector.get_books_genre() == {"Дюна": "Фантастика", "Оно": ""}

    # Проверка, что книги с возрастным рейтингом не попадают в список детских.
    def test_get_books_for_children(self):
        collector = BooksCollector()
        collector.add_new_book("Дюна")
        collector.add_new_book("Оно")
        collector.add_new_book("Смешарики")
        collector.set_book_genre("Дюна", "Фантастика")
        collector.set_book_genre("Оно", "Ужасы")
        collector.set_book_genre("Смешарики", "Мультфильмы")
        children_books = collector.get_books_for_children()
        assert "Оно" not in children_books
        assert "Дюна" in children_books
        assert "Смешарики" in children_books
        assert len(children_books) == 2

    # Проверка добавления в избранное: только один раз, без дублей.
    def test_add_book_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book("Дюна")
        collector.add_book_in_favorites("Дюна")
        collector.add_book_in_favorites("Дюна")
        assert collector.get_list_of_favorites_books() == ["Дюна"]

    # Проверка удаления из избранного: удаляется только книга, которая там была.
    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book("Дюна")
        collector.add_new_book("Оно")
        collector.add_book_in_favorites("Дюна")
        collector.delete_book_from_favorites("Оно")
        collector.delete_book_from_favorites("Дюна")
        assert collector.get_list_of_favorites_books() == []
