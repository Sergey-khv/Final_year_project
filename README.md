# Final_year_project

## Шаблон для автоматизации тестирования на python

### Шаги
1. Склонировать проект 'git clone https://github.com/Sergey-khv/Final_year_project.git
2. Установить зависимости 'pip3 install -r requirements.txt'
3. Запустить тесты 'pytest'
4. Сгенерировать отчет 'allure generate allure-files -o allure-report'
5. Открыть отчет 'allure open allure-report'

### Стек:
- pytest
- selenium
- requests
- allure
- configparser
- json

### Структура:
- ./test - тесты
- ./page - описание страниц
- ./api - хелперы для работы с API
- ./configuration - провайдер настроек
   - test_config.ini - настройки для тестов
- ./testdata - провайдер настроек данных
   - test_data.json

### Полезные ссылки
- [Подсказка по markdown](https://www.markdownguide.org/basic-syntax/)
- [pip freeze] (https://pip.pypa.io/en/stable/cli/pip_freeze/)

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
   - Windows: `python -m venv .venv && .venv\Scripts\activate`
   - Linux/macOS: `python3 -m venv .venv && source .venv/bin/activate`
3. Установить зависимости:
   `pip3 install -r requirements.txt`
4. Подготовить `test_data.json` в корне проекта (в git не хранится, см. `.gitignore`):
   ```json
   {
       "key": "<API-ключ YouGile>",
       "email": "<email>",
       "password": "<пароль>",
       "username": "<имя>",
       "companyId": "<UUID компании>",
       "projectId": "<UUID проекта>",
       "baseUrl": "https://ru.yougile.com/api-v2"
   }