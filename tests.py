import pytest
from main import BooksCollector


@pytest.fixture
def collector():
    return BooksCollector()


class TestBooksCollector:

    def test_add_new_book_add_two_books(self, collector):
        collector.add_new_book("Гордость и предубеждение и зомби")
        collector.add_new_book("Что делать, если ваш кот хочет вас убить")
        assert len(collector.get_books_genre()) == 2

    @pytest.mark.parametrize("name", ["", "A" * 41])
    def test_add_new_book_invalid_length_not_added(self, collector, name):
        collector.add_new_book(name)
        assert name not in collector.get_books_genre()

    def test_set_book_genre_assigns_genre_if_valid(self, collector):
        collector.add_new_book("Гарри Поттер")
        collector.set_book_genre("Гарри Поттер", "Фантастика")
        assert collector.get_book_genre("Гарри Поттер") == "Фантастика"

    def test_set_book_genre_does_not_set_invalid_genre(self, collector):
        collector.add_new_book("Шерлок Холмс")
        collector.set_book_genre("Шерлок Холмс", "Неизвестный жанр")
        assert collector.get_book_genre("Шерлок Холмс") == ""

    def test_get_book_genre_returns_none_if_no_such_book(self, collector):
        assert collector.get_book_genre("Несуществующая книга") is None

    def test_get_books_with_specific_genre_returns_correct_list(self, collector):
        collector.add_new_book("Гарри Поттер")
        collector.set_book_genre("Гарри Поттер", "Фантастика")
        collector.add_new_book("Шерлок Холмс")
        collector.set_book_genre("Шерлок Холмс", "Детективы")
        assert collector.get_books_with_specific_genre("Фантастика") == ["Гарри Поттер"]

    def test_get_books_genre_returns_full_dictionary(self, collector):
        collector.add_new_book("Гарри Поттер")
        collector.set_book_genre("Гарри Поттер", "Фантастика")
        assert collector.get_books_genre() == {"Гарри Поттер": "Фантастика"}

    @pytest.mark.parametrize(
        "book,genre,is_for_children",
        [
            ("Винни Пух", "Мультфильмы", True),
            ("Оно", "Ужасы", False),
        ],
    )
    def test_get_books_for_children_filters_age_restricted(self, collector, book, genre, is_for_children):
        collector.add_new_book(book)
        collector.set_book_genre(book, genre)
        result = collector.get_books_for_children()
        assert (book in result) == is_for_children

    def test_add_book_in_favorites_adds_book_once(self, collector):
        collector.add_new_book("Гарри Поттер")
        collector.add_book_in_favorites("Гарри Поттер")
        collector.add_book_in_favorites("Гарри Поттер")
        assert collector.get_list_of_favorites_books() == ["Гарри Поттер"]

    def test_delete_book_from_favorites_removes_book(self, collector):
        collector.add_new_book("Гарри Поттер")
        collector.add_book_in_favorites("Гарри Поттер")
        collector.delete_book_from_favorites("Гарри Поттер")
        assert "Гарри Поттер" not in collector.get_list_of_favorites_books()
