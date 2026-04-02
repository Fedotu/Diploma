import allure
import pytest

"""Тесты для поиска фильмов"""


@allure.title("Успешный поиск фильма 'библиотекари'")
@allure.story("API: Поиск фильмов")
@pytest.mark.api
def test_search_movie_success(movie_api):
    """Тест успешного поиска фильма 'библиотекари'"""

    with allure.step("Выполняем запрос на поиск фильма 'библиотекари'"):
        response = movie_api.search_movie("библиотекари")
        allure.attach(
            "Запрос: библиотекари",
            name="Параметры запроса",
            attachment_type=allure.attachment_type.TEXT
        )

    with allure.step("Проверяем статус код ответа"):
        movie_api.check_status(response, 200)

    with allure.step("Проверяем структуру ответа"):
        data = movie_api.check_structure(response)

    with allure.step("Проверяем данные фильма"):
        movie_api.check_first_movie(data, "Библиотекари", "tv-series")
