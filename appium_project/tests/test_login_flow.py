from pages.login_page import LoginPage
from pages.password_page import PasswordPage
from pages.push_permission_page import PushPermissionPage

def test_login_and_push_permission(driver):
    login_page = LoginPage(driver)
    password_page = PasswordPage(driver)
    push_page = PushPermissionPage(driver)

    print("[TEST] Вводимо телефон")
    login_page.enter_phone("0667265917")
    login_page.tap_next()

    print("[TEST] Вводимо пароль")
    password_page.enter_password("12345678aA")
    password_page.tap_login()  # ✅ правильний метод

    print("[TEST] Очікуємо пуш-попап")
    push_page.wait_push_popup()
    push_page.allow_push()

    assert True



