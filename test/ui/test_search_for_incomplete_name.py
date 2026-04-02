import allure
import pytest
from Main_page.ui_helpers import KinopoiskHelpers
from Main_page.Main_ui import ManePage


@allure.title("Поиск по неполному названию фильма")
@allure.story("UI: Поиск фильмов")
@pytest.mark.ui
def test_movie_link(driver) -> None:
    """
    Тест проверяет, что при неполном названии, поиск будет
    отображать искомый фильм
    """
    # Открываем Кинопоиск
    driver.get("https://www.kinopoisk.ru")

    # Подготавливаем страницу (капча + баннер)
    helpers = KinopoiskHelpers(driver)
    manepage = ManePage(driver)
    helpers.prepare_page()

    # название фильма
    film = "Крестный отец"

    # Поиск фильма

    with allure.step("Найти фильм {film} через поиск"):
        manepage.search(film)

    helpers.handle_captcha()

    with allure.step("Проверить, что отображается ссылка на фильм"):
        manepage.movie_link(film)
