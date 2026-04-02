import allure
import pytest
from Main_page.ui_helpers import KinopoiskHelpers
from Main_page.Main_ui import ManePage


@allure.title("Поиск по неполному названию фильма")
@allure.story("UI: Поиск фильмов")
@pytest.mark.ui
def test_movie_actor(driver) -> None:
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

    # Имя актера
    actor = "Харрисон Форд"

    # Поиск фильма

    with allure.step("Найти фильм {'actor'} через поиск"):
        manepage.search(actor)

    helpers.handle_captcha()

    with allure.step("Проверить, что отображается ссылка на актера"):
        manepage.movie_link(actor)
