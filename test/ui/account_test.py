import allure
import pytest
import requests

from page.AuthPage import AuthPage
from page.MainPage import MainPage
from testdata.Dataprovider import DataProvider


@pytest.fixture
def logged_in_main_page(browser) -> MainPage:
    """Логин и возврат на главную (/team/)."""
    auth_page = AuthPage(browser)
    auth_page.go()
    auth_page.click_sign_in()
    auth_page.login_as(
        DataProvider().get("email"),
        DataProvider().get("password"),
    )
    auth_page.wait_logged_in()
    return MainPage(browser)


def test_open_account_settings(logged_in_main_page: MainPage):
    with allure.step("Перейти в настройки аккаунта"):
        logged_in_main_page.go_to_account_settings()
    with allure.step("Проверить URL /team/settings-account"):
        assert "/team/settings-account" in logged_in_main_page.get_current_url()


def test_open_projects_page(logged_in_main_page: MainPage):
    """Переход на страницу проектов /team/."""
    with allure.step("Перейти на страницу проектов"):
        logged_in_main_page.go_to_projects()
    with allure.step("Проверить, что URL содержит /team/"):
        assert "/team/" in logged_in_main_page.get_current_url()
    with allure.step("Проверить, что страница проектов загружена"):
        assert logged_in_main_page.is_projects_page_loaded(), (
            "Страница проектов не загружена"
        )


def test_account_info_via_api():
    """Проверка данных пользователя через API (get_me)."""
    base_url = DataProvider().get("baseUrl") or "https://ru.yougile.com/api-v2"
    headers = {
        "Authorization": f"Bearer {DataProvider().get_token()}",
        "Content-Type": "application/json",
    }
    with allure.step("GET /users/me — данные текущего пользователя"):
        r = requests.get(f"{base_url}/users/me", headers=headers)
    with allure.step(f"Проверить статус 200, получен {r.status_code}"):
        assert r.status_code == 200, f"Ожидался 200, получен {r.status_code}: {r.text}"
    body = r.json()
    with allure.step("Проверить, что в ответе есть email"):
        assert body.get("email") == DataProvider().get("email"), (
            f"Email не совпадает: {body.get('email')}"
        )
    with allure.step("Проверить, что в ответе есть id пользователя"):
        assert body.get("id"), f"Нет id пользователя: {body}"
