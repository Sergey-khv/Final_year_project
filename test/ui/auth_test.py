import allure

from page.AuthPage import AuthPage
from page.MainPage import MainPage
from testdata.Dataprovider import DataProvider


def test_auth(browser):
    email = DataProvider().get("email")
    password = DataProvider().get("password")
    username = DataProvider().get("username")

    auth_page = AuthPage(browser)
    auth_page.go()

    with allure.step("Авторизоваться по email и паролю"):
        auth_page.login_as(email, password)

    main_page = MainPage(browser)

    with allure.step("Перейти на страницу настроек аккаунта"):
        main_page.go_to_account_settings()

    with allure.step("Открыть меню аккаунта"):
        main_page.open_menu()

    info = main_page.get_account_info()
    current_url = main_page.get_current_url()

    with allure.step(f"Проверить, что URL {current_url} содержит /team/"):
        assert "/team/" in current_url, f"Ожидался /team/, получен {current_url}"

    with allure.step(f"Проверить имя пользователя: {username}"):
        assert info[0] == username

    with allure.step(f"Проверить email пользователя: {email}"):
        assert info[1] == email
