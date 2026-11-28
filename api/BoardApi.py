import requests


class BoardApi:
    def __init__(self, base_url: str, key: str, company_id: str) -> None:
        self.base_url = base_url
        self.key = key
        self.company_id = company_id

    def _headers(self) -> dict:
        return {
            "Authorization": f"Bearer {self.key}",
            "Content-Type": "application/json",
        }

    def get_all_boards_by_project(self, project_id: str) -> list:
        """Список неудалённых досок проекта (content из пагинированного ответа)."""
        path = f"{self.base_url}/boards"
        params = {"projectId": project_id}
        resp = requests.get(path, headers=self._headers(), params=params)
        data = resp.json()
        if isinstance(data, dict):
            boards = data.get("content", [])
        else:
            boards = data
        return [b for b in boards if not b.get("deleted", False)]

    def create_board(self, title: str, project_id: str) -> dict:
        """Создать доску в проекте."""
        path = f"{self.base_url}/boards"
        body = {
            "title": title,
            "projectId": project_id,
        }
        resp = requests.post(path, headers=self._headers(), json=body)
        return resp.json()

    def delete_board_by_id(self, board_id: str) -> dict:
        """Удаление доски: PUT /boards/{id} с deleted=true."""
        path = f"{self.base_url}/boards/{board_id}"
        body = {"deleted": True}
        resp = requests.put(path, headers=self._headers(), json=body)
        return resp.json()
