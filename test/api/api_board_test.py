import allure
import pytest

from api.BoardApi import BoardApi
from testdata.Dataprovider import DataProvider


@pytest.fixture
def project_id() -> str:
    return DataProvider().get("projectId")


def test_get_boards(api_client: BoardApi, project_id: str):
    with allure.step("Запросить список досок проекта"):
        boards = api_client.get_all_boards_by_project(project_id)
    with allure.step("Проверить, что ответ — список"):
        assert isinstance(boards, list), f"Ожидался list, получен {type(boards)}"


def test_create_board(api_client: BoardApi, project_id: str):
    title = "Test board"

    with allure.step("Получить список досок до создания"):
        count_before = len(api_client.get_all_boards_by_project(project_id))

    with allure.step(f"Создать доску '{title}'"):
        resp = api_client.create_board(title, project_id)
        board_id = resp.get("id")
        assert board_id is not None, f"Нет id в ответе: {resp}"

    with allure.step("Получить список досок после создания"):
        count_after = len(api_client.get_all_boards_by_project(project_id))

    with allure.step(f"Проверить: было {count_before}, стало {count_after}"):
        assert count_after - count_before == 1, (
            f"Ожидалось +1 доска, было {count_before}, стало {count_after}"
        )

    with allure.step("Удалить созданную доску (cleanup)"):
        api_client.delete_board_by_id(board_id)


def test_delete_board(api_client: BoardApi, project_id: str):
    with allure.step("Создать доску для удаления"):
        resp = api_client.create_board("Board to delete", project_id)
        board_id = resp.get("id")
        assert board_id is not None, f"Нет id в ответе: {resp}"

    with allure.step("Получить список досок до удаления"):
        count_before = len(api_client.get_all_boards_by_project(project_id))

    with allure.step(f"Удалить доску {board_id}"):
        api_client.delete_board_by_id(board_id)

    with allure.step("Получить список досок после удаления"):
        count_after = len(api_client.get_all_boards_by_project(project_id))

    with allure.step(f"Проверить: было {count_before}, стало {count_after}"):
        assert count_before - count_after == 1, (
            f"Ожидалось -1 доска, было {count_before}, стало {count_after}"
        )
