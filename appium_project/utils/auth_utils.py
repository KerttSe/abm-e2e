from pages.login_page import LoginPage
from pages.password_page import PasswordPage
from pages.push_permission_page import PushPermissionPage


def is_user_logged_in(driver):
    # тут логіка, яка перевіряє, чи юзер залогінений
    return False  # тимчасово так, щоб форсити логін


def perform_login_flow(driver, phone, password):
    login_page = LoginPage(driver)
    password_page = PasswordPage(driver)
    push_page = PushPermissionPage(driver)

    login_page.enter_phone(phone)
    login_page.tap_next()
    password_page.enter_password(password)
    password_page.tap_login()

    try:
        push_page.handle_push_popup_if_visible()
    except:
        print("[INFO] Push-попап не зʼявився — продовжуємо без нього.")


def restart_app(driver):
    driver.terminate_app("com.abmloyalty")
    driver.activate_app("com.abmloyalty")
