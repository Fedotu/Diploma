import allure
import json
import requests


class MovieApiClient:
    """Класс с методами для работы с API"""

    def __init__(self, base_url, api_key):
        """Инициализация с API клиентом"""
        self.base_url = base_url
        self.api_key = api_key
        self.headers = {
            "X-API-KEY": api_key,
            "Content-Type": "application/json"
        }

    @allure.step("Выполняем запрос на получение случайного фильма")
    def get_random_movie(self):
        """Получение случайного фильма"""
        url = f"{self.base_url}/movie/random"
        response = requests.get(url, headers=self.headers)

        allure.attach(
            f"GET {url}",
            name="Параметры запроса",
            attachment_type=allure.attachment_type.TEXT
        )

        return response

    @allure.step("Выполняем поиск фильма '{film_name}'")
    def search_movie(self, film_name: str) -> tuple:
        """Поиск фильма"""
        url = f"{self.base_url}/movie/search"
        params = {"query": film_name}
        response = requests.get(url, headers=self.headers, params=params)

        allure.attach(
            f"Запрос: {film_name}",
            name="Параметры запроса",
            attachment_type=allure.attachment_type.TEXT
        )

        return response

    @allure.step("Проверяем статус код ответа")
    def check_status(self, response, expected_code: int = 200):
        """Проверка статус кода"""
        allure.attach(
            str(response.status_code),
            name="Статус код",
            attachment_type=allure.attachment_type.TEXT
        )
        assert response.status_code == expected_code, \
            f"Ожидался статус {expected_code}, получен {response.status_code}"

    @allure.step("Проверяем структуру ответа")
    def check_structure(self, response):
        """Проверка структуры ответа"""
        data = response.json()

        allure.attach(
            json.dumps(data, indent=2, ensure_ascii=False),
            name="Полный ответ API",
            attachment_type=allure.attachment_type.JSON
        )

        assert "docs" in data, "Поле 'docs' отсутствует"
        assert len(data["docs"]) > 0, "Список фильмов пуст"

        return data

    @allure.step("Проверяем данные первого фильма")
    def check_first_movie(self, data, expected_name: str, expected_type: str):
        """Проверка названия и типа первого фильма"""
        movie = data["docs"][0]

        allure.attach(
            json.dumps(movie, indent=2, ensure_ascii=False),
            name="Данные первого фильма",
            attachment_type=allure.attachment_type.JSON
        )

        assert movie["name"] == expected_name, \
            f"Название не совпадает. Ожидалось: {expected_name}, \
                получено: {movie['name']}"
        assert movie["type"] == expected_type, \
            f"Тип не совпадает. Ожидался: {expected_type}, \
                получен: {movie['type']}"

    @allure.step("Выполняем поиск фильма с параметрами")
    def search_movie_with_params(self, params: dict):
        """Поиск фильма с произвольными параметрами"""
        url = f"{self.base_url}/movie/search"
        response = requests.get(url, headers=self.headers, params=params)

        allure.attach(
            f"Параметры запроса: {params}",
            name="Параметры запроса",
            attachment_type=allure.attachment_type.TEXT
        )

        return response

    @allure.step("Проверяем статус код ошибки")
    def check_error_status(self, response):
        """Проверка статус кода ошибки (400-599)"""
        allure.attach(
            str(response.status_code),
            name="Статус код",
            attachment_type=allure.attachment_type.TEXT
        )
        assert 400 <= response.status_code <= 599, \
            f"Ожидался статус ошибки (400-599), получен {response.status_code}"

    @allure.step("Выполняем запрос на получение наград фильма")
    def get_movie_awards(self, movie_id: int, limit: int = 10):
        """Получение наград фильма по ID"""
        url = f"{self.base_url}/movie/awards"
        params = {
            "movieId": movie_id,
            "limit": limit
        }
        response = requests.get(url, headers=self.headers, params=params)

        allure.attach(
            f"Параметры запроса: movieId={movie_id}, limit={limit}",
            name="Параметры запроса",
            attachment_type=allure.attachment_type.TEXT
        )

        return response

    @allure.step("Проверяем структуру ответа с наградами")
    def check_awards_structure(self, response):
        """Проверка структуры ответа с наградами"""
        data = response.json()

        allure.attach(
            json.dumps(data, indent=2, ensure_ascii=False),
            name="Полный ответ API",
            attachment_type=allure.attachment_type.JSON
        )

        assert "docs" in data, "Поле 'docs' отсутствует"

        return data
