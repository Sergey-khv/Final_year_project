import allure
import pytest

from api.BoardApi import BoardApi
from testdata.Dataprovider import DataProvider


@pytest.fixture
def project_id() -> str:
    return DataProvider().get("projectId")


@pytest.fixture
def board_for_columns(api_client: BoardApi, project_id: str) -> str:
    with allure.step("Создать доску для тестов колонок"):
        resp = api_client.create_board("Board for column tests", project_id)
        board_id = resp.get("id")
        assert board_id is not None, f"Нет id доски: {resp}"
    yield board_id
    with allure.step("Удалить доску (cleanup)"):
        api_client.delete_board_by_id(board_id)


@allure.story("API: Колонки")
@allure.title("Создание колонки на доске")
@pytest.mark.api
def test_create_column(api_client: BoardApi, board_for_columns: str) -> None:
    title = "Test column"

    with allure.step("Получить колонки до создания"):
        cols_before = api_client.get_columns_by_board(board_for_columns)

    with allure.step(f"Создать колонку '{title}'"):
        resp = api_client.create_column(title, board_for_columns)
        column_id = resp.get("id")
        assert column_id is not None, f"Нет id колонки: {resp}"

    with allure.step("Получить колонки после создания"):
        cols_after = api_client.get_columns_by_board(board_for_columns)

    with allure.step("Проверить, что колонок стало на 1 больше"):
        assert len(cols_after) - len(cols_before) == 1, (
            f"Ожидалось +1, было {len(cols_before)}, стало {len(cols_after)}"
        )


@allure.story("API: Колонки")
@allure.title("Получение списка колонок доски")
@pytest.mark.api
def test_get_columns(api_client: BoardApi, board_for_columns: str) -> None:
    with allure.step("Запросить колонки доски"):
        cols = api_client.get_columns_by_board(board_for_columns)
    with allure.step("Проверить, что ответ — список"):
        assert isinstance(cols, list), f"Ожидался list, получен {type(cols)}"
