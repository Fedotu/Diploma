import allure
import pytest

"""Тесты для поиска фильмов с ошибками в названии"""


@allure.title("Поиск фильма с ошибкой в названии 'бибиотекари'")
@allure.story("API: Поиск фильмов")
@pytest.mark.api
def test_search_movie_with_typo(movie_api):
    """Тест поиска фильма с ошибкой в названии 'бибиотекари'"""

    params = {
        "page": 1,
        "limit": 10,
        "query": "бибиотекари"
    }

    response = movie_api.search_movie_with_params(params)
    movie_api.check_status(response, 200)

    response_text = response.text

    # Проверки из Postman
    assert "Библиотекари" in response_text, \
        "Ответ должен содержать 'Библиотекари'"
    assert "The Librarians" in response_text, \
        "Ответ должен содержать 'The Librarians'"
    assert "tv-series" in response_text, \
        "Ответ должен содержать 'tv-series'"
