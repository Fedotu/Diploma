import allure
import pytest
from selenium.webdriver.common.by import By
from Main_page.ui_helpers import KinopoiskHelpers
from Main_page.Main_ui import ManePage


@allure.title("Открывается гиперссылка «В главных ролях»")
@allure.story("UI: Работа со страницей фильма")
@pytest.mark.ui
def test_strring(driver) -> None:
    """
    Тест проверяет, что при открытии гиперссылки «В главных ролях»,
    откроется страница с актерами фильма
    """
    # Открываем Кинопоиск
    driver.get("https://www.kinopoisk.ru")

    # Подготавливаем страницу (капча + баннер)
    helpers = KinopoiskHelpers(driver)
    manepage = ManePage(driver)
    helpers.prepare_page()

    # название фильма
    film = "Крестный отец"
    link = film
    # гиперссылка "в главных ролях"
    cast_link = By.CSS_SELECTOR, \
        "[data-tid='kp-ui.section-title.more-link']"
    # значение 1 из актеров фильма
    cast_in_film = By.XPATH, \
        "//a[contains(@href, '/name/')]"

    # Поиск фильма
    with allure.step("Найти фильм {film} через поиск"):
        manepage.search(film)

    helpers.handle_captcha()

    # Переход на страницу фильма
    with allure.step(f"Нажать на ссылку фильма {film}"):
        manepage.movie_link_cl(link)

    helpers.handle_captcha()

    # Переход по ссылке "В главных ролях"
    with allure.step("Нажать на гиперссылку 'В главных ролях'"):
        manepage.link_starring(cast_link)

    helpers.handle_captcha()

    # Проверка открытия страницы с актерами
    with allure.step("Проверить, что открылась страница с актерами"):
        manepage.cast(cast_in_film)
