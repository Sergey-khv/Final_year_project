import configparser
import os


class ConfigProvider:
    def __init__(self) -> None:
        path = os.path.join(os.path.dirname(__file__), '..', 'test_config.ini')
        self.config = configparser.ConfigParser()
        self.config.read(path, encoding='utf-8')

    def get(self, section: str, key: str) -> str:
        return self.config.get(section, key)
