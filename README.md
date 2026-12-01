# Final_year_project

## Автоматизация тестирования YouGile (UI + API)

Учебный проект: автотесты для системы управления проектами YouGile.
Стек: pytest + Selenium + Requests + Allure + configparser + json.

### Тестируемые системы
- UI: https://ru.yougile.com/
- REST API: https://ru.yougile.com/api-v2

### Покрытие
**UI-тесты (Selenium + Page Object):**
- Авторизация: лендинг → «Войти» → форма → /team/ → «Мой профиль» → аватар.
- Редирект на /team/ после входа.
- Негативный вход: неверный пароль — форма логина остаётся.
- Переход в настройки аккаунта (/team/settings-account).
- Переход на страницу проектов (/team/).

**API-тесты (Requests):**
- Доски: список (фильтр projectId, только неудалённые), создание, soft-delete.
- Колонки: создание, список.
- Негативный: невалидный ключ → 401 + поле `error`.
- Параметризованное создание досок (pytest.mark.parametrize).
- Данные пользователя (get_me) — проверка через API.

### Шаги
1. Склонировать проект:
   `git clone https://github.com/Sergey-khv/Final_year_project.git`
2. Создать и активировать виртуальное окружение:
   - Windows: `python -m venv .venv .venv\Scripts\activate`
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
- flake8

### Структура
- ./test — тесты
- ./test/api — API-тесты:
- api_board_test.py — доски (get/create/delete, негативный 401, параметризация)
- api_column_test.py — колонки (create/get)
- ./test/ui — UI-тесты:
- auth_test.py — авторизация (3 теста)
- account_test.py — настройки, проекты, данные через API (3 теста)
- conftest.py — фикстуры (api_client — scope="session", browser)
- ./page — Page Object:
- AuthPage.py — авторизация
- MainPage.py — главная, настройки, проекты
- ./api — хелперы API (BoardApi.py)
- ./configuration — провайдер настроек (ConfigProvider.py)
- ./testdata — провайдер данных (Dataprovider.py, читает test_data.json)
- ./test_config.ini — настройки для тестов ([api] base_url)
- ./pytest.ini — конфигурация pytest (testpaths, pythonpath, alluredir)
- ./.flake8 — конфигурация flake8 (max-line-length = 120)
- ./requirements.txt — зависимости
- ./.gitignore — исключения (test_data.json, allure-files/, allure-report/, repomix-output.md, .venv/)