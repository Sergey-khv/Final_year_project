import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AuthPage:

    def __init__(self, driver: WebDriver) -> None:
        self.__url = "https://ru.yougile.com/team/"
        self.__driver = driver
        self.__wait = WebDriverWait(driver, 10)

    @allure.step("Открыть страницу авторизации")
    def go(self):
        self.__driver.get(self.__url)

    @allure.step("Авторизоваться: email={email}")
    def login_as(self, email: str, password: str):
        # 1. Поле email
        email_input = self.__wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='email']"))
        )
        email_input.clear()
        email_input.send_keys(email)

        # 2. Поле пароля: если не появилось за 3 сек — вход двухшаговый, жмём «Далее»
        try:
            password_input = WebDriverWait(self.__driver, 3).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='password']"))
            )
        except Exception:
            submit_btn = self.__wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH,
                     "//button[contains(@type, 'submit') or contains(text(), 'Войти') "
                     "or contains(text(), 'Далее') or contains(text(), 'Продолжить')]")
                )
            )
            submit_btn.click()
            password_input = self.__wait.until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='password']"))
            )

        password_input.clear()
        password_input.send_keys(password)

        # 3. Финальная кнопка входа (div внутри form)
        login_btn = self.__wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "form div.cursor-pointer.select-none.relative")
            )
        )
        login_btn.click()

        # 4. Подтверждение входа — ждём, что URL ушёл со страницы логина
        self.__wait.until(EC.url_contains("/team/"))

        # 5. Переход на страницу настроек, где появляется аватар
        self.__driver.get("https://ru.yougile.com/team/settings-account")

        # 6. Ждём появления аватара (элемент MainPage)
        self.__wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, '[data-testid="header-member-menu-avatar"]')
            )
        )

    def get_current_url(self):
        return self.__driver.current_url
