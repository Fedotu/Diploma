import allure
import pytest

"""Тесты для получения наград фильмов"""


@allure.title("Получение наград случайного фильма")
@allure.story("API: Награды фильмов")
@pytest.mark.api
def test_get_random_movie_awards(movie_api):
    """Тест получения наград случайного фильма"""

    # Получаем случайный фильм
    random_movie_response = movie_api.get_random_movie()
    movie_api.check_status(random_movie_response, 200)

    random_movie_id = random_movie_response.json()["id"]

    # Получаем награды фильма
    awards_response = movie_api.get_movie_awards(random_movie_id, limit=10)
    movie_api.check_status(awards_response, 200)

    # Проверяем структуру ответа
    awards_data = movie_api.check_awards_structure(awards_response)

    # Дополнительные проверки
    assert isinstance(awards_data["docs"], list), "docs должен быть списком"
