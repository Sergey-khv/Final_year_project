import allure
import pytest

from page.AuthPage import AuthPage
from testdata.Dataprovider import DataProvider


@allure.story("UI: Авторизация")
@allure.title("Успешный вход и открытие профиля")
@pytest.mark.ui
def test_auth(browser) -> None:
    email = DataProvider().get("email")
    password = DataProvider().get("password")

    auth_page = AuthPage(browser)
    with allure.step("Открыть главную страницу YouGile"):
        auth_page.go()
    with allure.step("Нажать «Войти»"):
        auth_page.click_sign_in()
    with allure.step("Авторизоваться"):
        auth_page.login_as(email, password)
    with allure.step("Дождаться успешного входа"):
        auth_page.wait_logged_in()
    with allure.step("Открыть «Мой профиль»"):
        auth_page.open_my_profile()
    with allure.step("Дождаться загрузки аватара"):
        auth_page.wait_avatar()
    with allure.step("Проверить URL /team/settings-account"):
        assert "/team/settings-account" in auth_page.get_current_url()


@allure.story("UI: Авторизация")
@allure.title("Редирект на /team/ после входа")
@pytest.mark.ui
def test_auth_redirects_to_team(browser) -> None:
    email = DataProvider().get("email")
    password = DataProvider().get("password")
    auth_page = AuthPage(browser)
    with allure.step("Открыть лендинг и войти"):
        auth_page.go()
        auth_page.click_sign_in()
        auth_page.login_as(email, password)
        auth_page.wait_logged_in()
    with allure.step("Проверить, что URL содержит /team/"):
        assert "/team/" in auth_page.get_current_url()


@allure.story("UI: Авторизация")
@allure.title("Негативный вход: неверный пароль")
@pytest.mark.ui
def test_auth_invalid_password(browser) -> None:
    email = DataProvider().get("email")
    auth_page = AuthPage(browser)
    with allure.step("Открыть лендинг и нажать «Войти»"):
        auth_page.go()
        auth_page.click_sign_in()
    with allure.step("Ввести неверный пароль"):
        auth_page.login_as(email, "wrong_password_12345")
    with allure.step("Проверить, что форма логина всё ещё отображается"):
        assert auth_page.is_login_form_displayed(), (
            "Ожидалась форма логина после неверного пароля"
        )
    