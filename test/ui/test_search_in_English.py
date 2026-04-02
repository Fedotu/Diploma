import allure
import pytest
from Main_page.ui_helpers import KinopoiskHelpers
from Main_page.Main_ui import ManePage


@allure.title("Поиск на английском языке с заглавными буквами")
@allure.story("UI: Поиск фильмов")
@pytest.mark.ui
def test_in_English(driver) -> None:
    """
    Тест проверяет, что при поиске фильма по английскому названию
    откроется правильный фильм
    """
    # Открываем Кинопоиск
    driver.get("https://www.kinopoisk.ru")

    # Подготавливаем страницу (капча + баннер)
    helpers = KinopoiskHelpers(driver)
    helpers.prepare_page()
    manepage = ManePage(driver)
    helpers.handle_captcha()

    film = "The Godfather"
    expected_title = "Крестный отец"

    # Поиск фильма
    with allure.step("Найти фильм {film} через поиск"):
        manepage.search(film)

    with allure.step("Проверить, что отображается ссылка на фильм"):
        # Проверяем наличие фильма в списке
        manepage.movie_link(expected_title)
