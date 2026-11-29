import allure

from page.AuthPage import AuthPage
from testdata.Dataprovider import DataProvider


def test_auth(browser):
    email = DataProvider().get("email")
    password = DataProvider().get("password")

    auth_page = AuthPage(browser)

    with allure.step("Открыть главную страницу YouGile"):
        auth_page.go()

    with allure.step("Нажать «Войти»"):
        auth_page.click_sign_in()

    with allure.step("Авторизоваться"):
        auth_page.login_as(email, password)

    with allure.step("Открыть «Мой профиль»"):
        auth_page.open_my_profile()

    with allure.step("Дождаться загрузки аватара"):
        auth_page.wait_avatar()

    with allure.step("Проверить, что открыта страница настроек аккаунта"):
        current_url = auth_page.get_current_url()
        assert "/team/settings-account" in current_url, (
            f"Ожидалась /team/settings-account, получен {current_url}"
        )
