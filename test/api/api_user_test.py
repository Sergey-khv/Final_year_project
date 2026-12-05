import allure
import pytest
import requests

from testdata.Dataprovider import DataProvider


@allure.story("API: Пользователь")
@allure.title("Данные текущего пользователя через API")
@pytest.mark.api
def test_account_info_via_api() -> None:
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
