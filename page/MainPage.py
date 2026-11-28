import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MainPage:

    def __init__(self, driver: WebDriver) -> None:
        self.__driver = driver

    @allure.step("Получить текущий URL")
    def get_current_url(self) -> str:
        return self.__driver.current_url

    @allure.step("Перейти на страницу настроек аккаунта")
    def go_to_account_settings(self):
        self.__driver.get("https://ru.yougile.com/team/settings-account")
        WebDriverWait(self.__driver, 10).until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, '[data-testid="account-menu-account-section"]')
            )
        )

    @allure.step("Открыть меню аккаунта")
    def open_menu(self):
        avatar = WebDriverWait(self.__driver, 10).until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, '[data-testid="header-member-menu-avatar"]')
            )
        )
        avatar.click()

    @allure.step("Прочитать информацию о пользователе")
    def get_account_info(self) -> list[str]:
        WebDriverWait(self.__driver, 10).until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, '[data-testid="account-menu-account-section"]')
            )
        )
        container = self.__driver.find_element(
            By.CSS_SELECTOR,
            '[data-testid="account-menu-account-section"]>div>div:last-child'
        )
        fields = container.find_elements(By.CSS_SELECTOR, 'div')
        assert len(fields) >= 2, f"Ожидалось минимум 2 поля, найдено {len(fields)}"
        name = fields[0].text
        email = fields[1].text
        return [name, email]
