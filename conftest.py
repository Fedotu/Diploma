import pytest
import allure
import os
from dotenv import load_dotenv
from selenium import webdriver
from Main_page.Main_api import MovieApiClient

load_dotenv()


@pytest.fixture
def driver():
    """Фикстура для создания драйвера"""
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")
    # блокирует запросы сайтов на показ push-уведомлений
    options.add_argument("--disable-notifications")
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)

    yield driver

    driver.quit()


@pytest.fixture(scope="session")
def movie_api():
    """Фикстура с API клиентом для всех тестов"""
    # Пытаемся получить ключ из переменных окружения
    base_url = os.getenv("BASE_URL")
    api_key = os.getenv("API_KEY")

    # Проверяем, что ключ найден
    if not api_key:
        pytest.fail("API_KEY не найден. Проверьте файл .env")

    if not base_url:
        pytest.fail("BASE_URL не найден. Проверьте файл .env")

    return MovieApiClient(base_url, api_key)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        if "driver" in item.fixturenames:
            driver = item.funcargs["driver"]
            allure.attach(
                driver.get_screenshot_as_png(),
                name=f"Ошибка в тесте {item.name} (стадия: {rep.when})",
                attachment_type=allure.attachment_type.PNG
            )
