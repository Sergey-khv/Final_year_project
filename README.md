# Final_year_project

## Автоматизация тестирования YouGile (UI + API)

Учебный проект: автотесты для системы управления проектами YouGile.
Стек: pytest + Selenium + Requests + Allure + configparser + json.

### Тестируемые системы
- UI: https://ru.yougile.com/
- REST API: https://ru.yougile.com/api-v2

### Покрытие
- UI: авторизация (лендинг → «Войти» → форма → /team/ → «Мой профиль» → данные аккаунта).
- API: доски (список, создание, soft-delete), колонки (создание, список).
- API (негативный): невалидный ключ → 401 + поле `error`.

### Шаги
1. Склонировать проект:
   `git clone https://github.com/Sergey-khv/Final_year_project.git`
2. Создать и активировать виртуальное окружение:
   - Windows: `python -m venv .venv.venv\Scripts\activate`
   - Linux/macOS: `python3 -m venv .venv source .venv/bin/activate`
3. Установить зависимости:
   `pip3 install -r requirements.txt`
4. Подготовить `test_data.json` в корне проекта (в git не хранится, см. `.gitignore`):
   ```json
   {
       "key": "IQ4040KG8p36q86PD8cKSM6dOcF8A40VYezk9X0bEGMmijHHAAaubTCXEXh4mYm4",
       "email": "paray@mail.ru",
       "password": "w9wfFjGf6!pDfS8",
       "username": "Сергей",
       "companyId": "0909e8f1-7a10-401a-abaa-be1a8bdc25b1",
       "projectId": "74fd3706-1e27-48a1-9167-4ba283139b03",
       "baseUrl": "https://ru.yougile.com/api-v2"
   }
Ключ получается через POST /api-v2/auth/keys (email, password, companyId).

5. Запустить тесты:
   pytest

6. Сгенерировать отчёт Allure:
   allure generate allure-files -o allure-report --clean

7. Открыть отчёт:
   allure open allure-report

### Стек
- pytest
- selenium
- requests
- allure-pytest
- configparser
- json

### Структура
- ./test — тесты
- ./test/api — API-тесты (api_board_test.py, api_column_test.py)
- ./test/ui — UI-тесты (auth_test.py)
- conftest.py — фикстуры (api_client, browser)
- ./page — Page Object (AuthPage.py, MainPage.py)
- ./api — хелперы API (BoardApi.py)
- ./configuration — провайдер настроек (ConfigProvider.py)
- ./testdata — провайдер данных (Dataprovider.py; читает test_data.json)
- ./test_config.ini — настройки для тестов ([api] base_url)
- ./pytest.ini — конфигурация pytest (testpaths, pythonpath, alluredir)
- ./requirements.txt — зависимости
- ./.gitignore — исключения (в т.ч. test_data.json, allure-files/, .venv/)

### Примечания
test_data.json содержит секреты (API-ключ, пароль) и не коммитится. Создаётся локально по шаблону из шага 4.

Удаление доски в YouGile — soft-delete (PUT /boards/{id} с {"deleted": true}); список досок фильтруется по deleted=false.

Лимит API — 50 запросов/мин на компанию.

Allure-артефакты (allure-files/, allure-report/) в git не коммитятся.

### Полезные ссылки
- [Подсказка по markdown](https://www.markdownguide.org/basic-syntax/)