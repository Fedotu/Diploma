import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import NoSuchElementException


class KinopoiskHelpers:
    """Класс с вспомогательными методами для Кинопоиска"""

    def __init__(self, driver):
        self.driver = driver

    def handle_captcha(self):
        """Обработка капчи, если она появилась"""
        try:
            # Проверяем, есть ли кнопка "Я человек" (капча)
            captcha_button = WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable((By.ID, "js-button"))
            )
            with allure.step("Проверить капчу"):
                allure.attach(
                    self.driver.get_screenshot_as_png(),
                    name="Скриншот капчи, если он есть",
                    attachment_type=allure.attachment_type.PNG
                )
                captcha_button.click()

        except TimeoutException:
            # Если капчи нет, просто продолжаем(скриншот)
            with allure.step("Капча не обнаружена"):  # или pass
                allure.attach(
                    self.driver.get_screenshot_as_png(),
                    name="Скриншот - капча отсутствует",
                    attachment_type=allure.attachment_type.PNG
                )
            # pass
        except NoSuchElementException:
            # Элемент капчи не найден(скриншот)
            with allure.step("Элемент капчи не найден"):  # или pass
                allure.attach(
                    self.driver.get_screenshot_as_png(),
                    name="Скриншот - элемент капчи не найден",
                    attachment_type=allure.attachment_type.PNG
                )
            # pass

    def close_ad_banner(self):
        """Закрытие рекламного баннера, если он есть"""
        try:
            close_button = WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, '.styles_root__mwAP6'))
            )

            with allure.step("Закрыть рекламный баннер"):
                allure.attach(
                    self.driver.get_screenshot_as_png(),
                    name="Скриншот рекламного баннера",
                    attachment_type=allure.attachment_type.PNG
                )
                close_button.click()
        except TimeoutException:
            # Элемент баннера не найден(скриншот)
            with allure.step("Рекламный баннер не обнаружен"):
                pass

    def prepare_page(self):
        """Подготовка страницы: обработка капчи и закрытие баннера"""
        self.handle_captcha()
        self.close_ad_banner()
