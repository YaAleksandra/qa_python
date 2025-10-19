from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
import pytest

class TestBooksCollector:

    @pytest.fixture
    def collector(self):
        return BooksCollector()
    
     # Тесты для add_new_book
    @pytest.mark.parametrize('book_name, expected', [
        ('Война и мир', True),  # валидное имя
        ('А', True),  # минимальная длина
        ('О' * 40, True),  # максимальная длина
        ('', False),  # пустая строка
        ('О' * 41, False),  # превышение длины
        (None, False),  # None вместо строки
    ])
    def test_add_new_book(self, collector, book_name, expected):
        """Тестируем добавление новой книги с разными именами."""
        collector.add_new_book(book_name)
        assert (book_name in collector.books_genre) == expected

    def test_add_duplicate_book(self, collector):
        """Тестируем, что дубликаты книг не добавляются."""
        collector.add_new_book('Преступление и наказание')
        collector.add_new_book('Преступление и наказание')
        assert len(collector.books_genre) == 1

    # Тесты для set_book_genre
    @pytest.mark.parametrize('genre, expected', [
        ('Фантастика', True),
        ('Ужасы', True),
        ('Детективы', True),
        ('Мультфильмы', True),
        ('Комедии', True),
        ('Роман', False),  # несуществующий жанр
        ('', False),  # пустой жанр
        (None, False),  # None вместо жанра
    ])
    def test_set_book_genre(self, collector, genre, expected):
        """Тестируем установку жанра для книги."""
        book_name = 'Тестовая книга'
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
        assert (collector.books_genre[book_name] == genre) == expected

    def test_set_genre_for_nonexistent_book(self, collector):
        """Тестируем установку жанра для несуществующей книги."""
        collector.set_book_genre('Несуществующая книга', 'Фантастика')
        assert 'Несуществующая книга' not in collector.books_genre

    # Тесты для get_book_genre
    def test_get_book_genre_existing_book(self, collector):
        """Тестируем получение жанра существующей книги."""
        book_name = 'Метро 2033'
        genre = 'Фантастика'
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
        assert collector.get_book_genre(book_name) == genre

    def test_get_book_genre_nonexistent_book(self, collector):
        """Тестируем получение жанра несуществующей книги."""
        assert collector.get_book_genre('Несуществующая книга') is None

    def test_get_book_genre_no_genre(self, collector):
        """Тестируем получение жанра книги без установленного жанра."""
        book_name = 'Книга без жанра'
        collector.add_new_book(book_name)
        assert collector.get_book_genre(book_name) == ''

    # Тесты для get_books_with_specific_genre
    @pytest.mark.parametrize('target_genre, expected_count', [
        ('Фантастика', 2),
        ('Ужасы', 1),
        ('Детективы', 0),
        ('Несуществующий', 0),
    ])
    def test_get_books_with_specific_genre(self, collector, target_genre, expected_count):
        """Тестируем получение книг по определенному жанру."""
        # Добавляем тестовые книги
        books = [
            ('Метро 2033', 'Фантастика'),
            ('Оно', 'Ужасы'),
            ('Звездные войны', 'Фантастика'),
            ('Книга без жанра', ''),
        ]
        
        for name, genre in books:
            collector.add_new_book(name)
            if genre:
                collector.set_book_genre(name, genre)
        
        result = collector.get_books_with_specific_genre(target_genre)
        assert len(result) == expected_count

    # Тесты для get_books_genre
    def test_get_books_genre(self, collector):
        """Тестируем получение всего словаря книг."""
        test_books = {'Книга1': 'Фантастика', 'Книга2': 'Ужасы'}
        collector.books_genre = test_books.copy()
        assert collector.get_books_genre() == test_books

    # Тесты для get_books_for_children
    def test_get_books_for_children(self, collector):
        """Тестируем получение книг, подходящих для детей."""
        books = [
            ('Мультфильм1', 'Мультфильмы'),  # подходит
            ('Комедия1', 'Комедии'),  # подходит
            ('Фантастика1', 'Фантастика'),  # подходит
            ('Ужасы1', 'Ужасы'),  # не подходит
            ('Детектив1', 'Детективы'),  # не подходит
            ('Без жанра', ''),  # не подходит
        ]
        
        for name, genre in books:
            collector.add_new_book(name)
            if genre:
                collector.set_book_genre(name, genre)
        
        children_books = collector.get_books_for_children()
        expected_books = ['Мультфильм1', 'Комедия1', 'Фантастика1']
        
        assert sorted(children_books) == sorted(expected_books)

    # Тесты для add_book_in_favorites
    def test_add_book_in_favorites(self, collector):
        """Тестируем добавление книги в избранное."""
        book_name = 'Любимая книга'
        collector.add_new_book(book_name)
        collector.add_book_in_favorites(book_name)
        assert book_name in collector.favorites

    def test_add_nonexistent_book_in_favorites(self, collector):
        """Тестируем добавление несуществующей книги в избранное."""
        collector.add_book_in_favorites('Несуществующая книга')
        assert 'Несуществующая книга' not in collector.favorites

    def test_add_duplicate_to_favorites(self, collector):
        """Тестируем, что дубликаты не добавляются в избранное."""
        book_name = 'Тестовая книга'
        collector.add_new_book(book_name)
        collector.add_book_in_favorites(book_name)
        collector.add_book_in_favorites(book_name)
        assert collector.favorites.count(book_name) == 1

    # Тесты для delete_book_from_favorites
    def test_delete_book_from_favorites(self, collector):
        """Тестируем удаление книги из избранного."""
        book_name = 'Книга для удаления'
        collector.add_new_book(book_name)
        collector.add_book_in_favorites(book_name)
        collector.delete_book_from_favorites(book_name)
        assert book_name not in collector.favorites

    def test_delete_nonexistent_from_favorites(self, collector):
        """Тестируем удаление несуществующей книги из избранного."""
        # Не должно быть ошибки
        collector.delete_book_from_favorites('Несуществующая книга')
        assert True  # Просто проверяем, что не упало

    # Тесты для get_list_of_favorites_books
    def test_get_list_of_favorites_books(self, collector):
        """Тестируем получение списка избранных книг."""
        favorite_books = ['Книга1', 'Книга2', 'Книга3']
        
        for book in favorite_books:
            collector.add_new_book(book)
            collector.add_book_in_favorites(book)
        
        assert collector.get_list_of_favorites_books() == favorite_books

    def test_get_empty_favorites_list(self, collector):
        """Тестируем получение пустого списка избранных книг."""
        assert collector.get_list_of_favorites_books() == []

    
        # Добавляем книги
        collector.add_new_book('Метро 2033')
        collector.add_new_book('Оно')
        collector.add_new_book('Том и Джерри')
        
        # Устанавливаем жанры
        collector.set_book_genre('Метро 2033', 'Фантастика')
        collector.set_book_genre('Оно', 'Ужасы')
        collector.set_book_genre('Том и Джерри', 'Мультфильмы')
        
        # Добавляем в избранное
        collector.add_book_in_favorites('Метро 2033')
        collector.add_book_in_favorites('Том и Джерри')
        
        # Проверяем результаты
        assert collector.get_book_genre('Метро 2033') == 'Фантастика'
        assert collector.get_books_with_specific_genre('Фантастика') == ['Метро 2033']
        assert 'Мультфильмы' in collector.get_books_for_children()
        assert collector.get_list_of_favorites_books() == ['Метро 2033', 'Том и Джерри']
        
