import json
import os


class DataProvider:

    def __init__(self) -> None:
        path = os.path.join(os.path.dirname(__file__), '..', 'test_data.json')
        with open(path, encoding='utf-8') as f:
            self.data = json.load(f)

    def get(self, prop: str) -> str:
        return self.data.get(prop)

    def get_token(self) -> str:
        return self.data.get("key")

    def get_company_id(self) -> str:
        return self.data.get("companyId")
