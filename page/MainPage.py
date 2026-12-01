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
    def go_to_account_settings(self) -> None:
        self.__driver.get("https://ru.yougile.com/team/settings-account")
        WebDriverWait(self.__driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH,
                 "//*[contains(., 'Сменить пароль') "
                 "or contains(., 'Сменить e-mail')]")
            )
        )

    @allure.step("Перейти на страницу проектов")
    def go_to_projects(self) -> None:
        self.__driver.get("https://ru.yougile.com/team/")
        WebDriverWait(self.__driver, 10).until(
            EC.presence_of_element_located((By.ID, "loggedin-container"))
        )

    @allure.step("Проверить, что страница проектов загружена")
    def is_projects_page_loaded(self) -> bool:
        try:
            WebDriverWait(self.__driver, 5).until(
                EC.presence_of_element_located((By.ID, "loggedin-container"))
            )
            return "/team/" in self.__driver.current_url
        except Exception:
            return False

    @allure.step("Открыть меню аккаунта")
    def open_menu(self) -> None:
        avatar = WebDriverWait(self.__driver, 10).until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, '[data-testid="header-member-menu-avatar"]')
            )
        )
        avatar.click()

    @allure.step("Прочитать информацию о пользователе")
    def get_account_info(self) -> list[str]:
        """Оставлено для совместимости; данные проверяются через API."""
        WebDriverWait(self.__driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(., 'Сменить пароль')]")
            )
        )
        inputs = self.__driver.find_elements(By.CSS_SELECTOR, "input")
        if len(inputs) >= 2:
            name = inputs[0].get_attribute("value")
            email = inputs[1].get_attribute("value")
            return [name, email]
        raise AssertionError(
            f"Не удалось найти поля имени/email, найдено input: {len(inputs)}"
        )
