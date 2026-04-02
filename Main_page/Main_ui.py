import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys


class ManePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def search(self, search_query: str):
        """
        Вод значения в поисковую строку на сайте
        """
        search_input = self.wait.until(
                EC.element_to_be_clickable(
                    (By.NAME, "kp_query"))
            )
        search_input.click()
        search_input.clear()
        search_input.send_keys(search_query)
        allure.attach(
            self.driver.get_screenshot_as_png(),
            name="Скриншот с введенным поисковым запросом",
            attachment_type=allure.attachment_type.PNG
        )
        search_input.send_keys(Keys.ENTER)

    def filter(self):
        """Отображения фильтра случайного фильтра по году"""
        year_filter = self.wait.until(
            EC.presence_of_element_located((
                By.ID, "search"
            ))
        )
        assert year_filter.is_displayed()
        allure.attach(
            self.driver.get_screenshot_as_png(),
            name="Скриншот с фильтром",
            attachment_type=allure.attachment_type.PNG
        )

    def movie_link_cl(self, link: str) -> None:
        """Переход на страницу искомого фильма"""
        film_link = self.wait.until(
                EC.element_to_be_clickable((
                    By.XPATH, f"//a[contains(text(), '{link}')]"
                ))
            )
        allure.attach(
                self.driver.get_screenshot_as_png(),
                name="Скриншот со ссылкой на фильм",
                attachment_type=allure.attachment_type.PNG
            )
        film_link.click()

    def movie_link(self, expected_title: str):
        # Проверяем наличие ссылки искомого запроса в поиске
        search_check = self.wait.until(
            EC.presence_of_element_located((
                By.XPATH, f"//a[contains(text(), '{expected_title}')]"
            ))
        )

        assert search_check.is_displayed()
        allure.attach(
            self.driver.get_screenshot_as_png(),
            name="Скриншот с поиском на английском языке",
            attachment_type=allure.attachment_type.PNG
        )

    def link_starring(self, starring_link: str):
        cast_link = self.wait.until(
            EC.element_to_be_clickable(
                (starring_link)
                )
        )
        allure.attach(
            self.driver.get_screenshot_as_png(),
            name="Скриншот со ссылкой 'В главных ролях'",
            attachment_type=allure.attachment_type.PNG
        )
        cast_link.click()

    def cast(self, cast_in_film) -> None:
        # Проверяем, что на странице есть контент с актерами
        # Прокручиваем страницу вверх
        self.driver.execute_script("window.scrollTo(0, 0);")
        assert "/cast/" in self.driver.current_url

        # Ждем, пока страница загрузится и прокрутится
        creators_header = self.wait.until(
            EC.presence_of_element_located((
                By.CSS_SELECTOR, "h1.breadcrumbs__head"
            ))
        )
        assert creators_header.is_displayed()

        # Проверяем, что есть хотя бы один актер
        actor_name = self.wait.until(
            EC.visibility_of_element_located(
                (cast_in_film)  # актер
                )
            )
        assert actor_name.is_displayed(), "Имена актеров не отображаются"

        allure.attach(
            self.driver.get_screenshot_as_png(),
            name="Скриншот страницы с актерами",
            attachment_type=allure.attachment_type.PNG
        )
