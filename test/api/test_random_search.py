import allure
import pytest

"""Тесты для поиска фильмов"""


@allure.title("Получение случайного фильма")
@allure.story("API: Поиск фильмов")
@pytest.mark.api
def test_get_random_movie(movie_api):
    """Тест получения случайного фильма"""
    response = movie_api.get_random_movie()
    movie_api.check_status(response, 200)

    data = response.json()

    # Проверка наличия полей
    required_fields = ["id", "names", "countries", "type", "year"]
    for field in required_fields:
        assert field in data, f"Поле '{field}' отсутствует в ответе"

    # Проверка типов данных
    assert isinstance(data["id"], int), "id должен быть числом"
    assert isinstance(data["names"], list), "names должен быть списком"
    assert isinstance(data["countries"], list), "countries должен быть списком"
    assert isinstance(data["type"], str), "type должен быть строкой"
    assert isinstance(data["year"], int), "year должен быть числом"

    # Дополнительные проверки структуры
    assert data["id"] > 0, "id должен быть положительным числом"
    assert data["year"] >= 1888, "Год должен быть корректным"
    assert data["type"] in ["movie", "tv-series", "cartoon"], \
        "Некорректный тип"
    assert len(data["names"]) > 0, "Должно быть хотя бы одно название"
    assert len(data["countries"]) > 0, "Должна быть хотя бы одна страна"
