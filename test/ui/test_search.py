import allure
import pytest
from Main_page.ui_helpers import KinopoiskHelpers
from Main_page.Main_ui import ManePage


@allure.title("Поиск с пустой строкой отображает фильтр случайного фильма")
@allure.story("UI: Поиск фильмов")
@pytest.mark.ui
def test_empty_search_shows_random_movie(driver) -> None:
    """
    Тест проверяет, что при пустом поисковом запросе
    отображается блок со случайным фильмом
    """
    # Открываем Кинопоиск
    driver.get("https://www.kinopoisk.ru")

    # Подготавливаем страницу (капча + баннер)
    helpers = KinopoiskHelpers(driver)
    mane = ManePage(driver)

    helpers.prepare_page()

    film = ""

    with allure.step("Искать пустую поисковую строку"):
        mane.search(film)

    helpers.prepare_page()

    with allure.step("Проверить, что отображается фильтр случайного фильма"):
        # Проверяем наличие ФИЛЬТРА по году
        mane.filter()
