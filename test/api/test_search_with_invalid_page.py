import allure
import pytest

"""Тесты для поиска фильмов с невалидными параметрами"""


@allure.title("Поиск фильма с отрицательным значением page")
@allure.story("API: Поиск фильмов")
@pytest.mark.api
def test_search_movie_with_negative_page(movie_api):
    """Тест поиска фильма с отрицательным значением page"""

    params = {"page": -5918621}
    response = movie_api.search_movie_with_params(params)
    movie_api.check_error_status(response)

    # Проверка что ответ не пустой
    assert response.text, "Ответ не должен быть пустым"
