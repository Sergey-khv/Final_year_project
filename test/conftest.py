import allure
import pytest
from selenium import webdriver

from api.BoardApi import BoardApi
from configuration.ConfigProvider import ConfigProvider
from testdata.Dataprovider import DataProvider


@pytest.fixture(scope="session")
def api_client() -> BoardApi:
    with allure.step("Инициализация API-клиента YouGile"):
        return BoardApi(
            ConfigProvider().get("api", "base_url"),
            DataProvider().get_token(),
            DataProvider().get_company_id(),
        )


@pytest.fixture
def browser():
    with allure.step("Открыть и настроить браузер"):
        browser = webdriver.Chrome()
        browser.implicitly_wait(4)
        browser.maximize_window()
        yield browser

    with allure.step("Закрыть браузер"):
        browser.quit()
