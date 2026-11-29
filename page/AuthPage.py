import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AuthPage:

    # Кнопка «Войти» на лендинге
    SIGN_IN_BTN = (
        By.CSS_SELECTOR,
        "a.sign-in-button"
    )
    # Поля ввода
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
    # Финальная кнопка входа в форме
    LOGIN_BTN = (
        By.XPATH,
        '//*[@id="root"]/div/div/div[1]/div/div[1]/form/div[3]/div'
    )
    # Пункт «Мой профиль» в боковом меню
    MY_PROFILE_BTN = (
        By.XPATH,
        "//div[contains(@class,'truncate') and contains(@class,'ml-6') "
        "and contains(@class,'text-14') and normalize-space()='Мой профиль']"
    )
    # Аватар на странице настроек аккаунта
    AVATAR = (
        By.CSS_SELECTOR,
        "#loggedin-container > div.loggedin-below.loggedin-page--settings-account.appear > "
        "div.flex.flex-row.flex-1.h-full > div.cnt-main.z-1.min-w-0.flex-1 > div > div > div"
        ".scrollbar-container.overflow-auto.top-0.absolute.bottom-0.w-full.pl-32.pr-24.ps.ps--active-y > "
        "div:nth-child(1) > div > div > div:nth-child(1) > div.flex.flex-col > "
        "div.flex.items-center.mb-16 > div:nth-child(1) > div > div"
    )

    def __init__(self, driver: WebDriver) -> None:
        self.__url = "https://ru.yougile.com/"
        self.__driver = driver
        self.__wait = WebDriverWait(driver, 15)

    @allure.step("Открыть главную страницу YouGile")
    def go(self):
        self.__driver.get(self.__url)

    @allure.step("Нажать кнопку «Войти» на лендинге")
    def click_sign_in(self):
        # JS-клик: обходит перекрытие элемента навигацией
        btn = self.__wait.until(EC.presence_of_element_located(self.SIGN_IN_BTN))
        self.__driver.execute_script("arguments[0].click();", btn)

    @allure.step("Авторизоваться: email={email}")
    def login_as(self, email: str, password: str):
        # 1. Email
        email_input = self.__wait.until(
            EC.visibility_of_element_located(self.EMAIL_INPUT)
        )
        email_input.clear()
        email_input.send_keys(email)

        # 2. Пароль (если форма двухшаговая — сначала «Далее»)
        try:
            password_input = WebDriverWait(self.__driver, 3).until(
                EC.visibility_of_element_located(self.PASSWORD_INPUT)
            )
        except Exception:
            next_btn = self.__wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH,
                     "//button[contains(@type,'submit') or contains(text(),'Далее') "
                     "or contains(text(),'Продолжить') or contains(text(),'Войти')]")
                )
            )
            next_btn.click()
            password_input = self.__wait.until(
                EC.visibility_of_element_located(self.PASSWORD_INPUT)
            )

        password_input.clear()
        password_input.send_keys(password)

        # 3. Финальная кнопка входа — XPath + fallback через JS
        login_btn = self.__wait.until(
            EC.presence_of_element_located(self.LOGIN_BTN)
        )
        try:
            self.__wait.until(
                EC.element_to_be_clickable(self.LOGIN_BTN)
            ).click()
        except Exception:
            self.__driver.execute_script("arguments[0].click();", login_btn)

        # 4. Дождаться загрузки /team/
        self.__wait.until(EC.url_contains("/team/"))
        self.__wait.until(
            EC.presence_of_element_located((By.ID, "loggedin-container"))
        )

    @allure.step("Открыть «Мой профиль»")
    def open_my_profile(self):
        btn = self.__wait.until(EC.element_to_be_clickable(self.MY_PROFILE_BTN))
        btn.click()

    @allure.step("Дождаться загрузки аватара на странице настроек")
    def wait_avatar(self):
        self.__wait.until(EC.visibility_of_element_located(self.AVATAR))

    def get_current_url(self):
        return self.__driver.current_url
