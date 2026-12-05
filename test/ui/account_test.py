import allure
import pytest

from page.AuthPage import AuthPage
from page.MainPage import MainPage
from testdata.Dataprovider import DataProvider


@pytest.fixture
def logged_in_main_page(browser) -> MainPage:
    auth_page = AuthPage(browser)
    auth_page.go()
    auth_page.click_sign_in()
    auth_page.login_as(
        DataProvider().get("email"),
        DataProvider().get("password"),
    )
    auth_page.wait_logged_in()
    return MainPage(browser)


@allure.story("UI: Настройки аккаунта")
@allure.title("Переход в настройки аккаунта")
@pytest.mark.ui
def test_open_account_settings(logged_in_main_page: MainPage) -> None:
    with allure.step("Перейти в настройки аккаунта"):
        logged_in_main_page.go_to_account_settings()
    with allure.step("Проверить URL /team/settings-account"):
        assert "/team/settings-account" in logged_in_main_page.get_current_url()


@allure.story("UI: Проекты")
@allure.title("Переход на страницу проектов")
@pytest.mark.ui
def test_open_projects_page(logged_in_main_page: MainPage) -> None:
    with allure.step("Перейти на страницу проектов"):
        logged_in_main_page.go_to_projects()
    with allure.step("Проверить, что URL содержит /team/"):
        assert "/team/" in logged_in_main_page.get_current_url()
    with allure.step("Проверить, что страница проектов загружена"):
        assert logged_in_main_page.is_projects_page_loaded(), (
            "Страница проектов не загружена"
        )
