import os
import time
import base64
import allure
import pytest
from datetime import datetime
from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from appium.webdriver.common.appiumby import AppiumBy
from pages.login_page import LoginPage


def pytest_addoption(parser):
    parser.addoption("--phone", action="store", default="0667265917")
    parser.addoption("--password", action="store", default="12345678aA")
    parser.addoption("--capture-video", action="store_true", help="Записувати відео тесту")
    parser.addoption("--capture-logcat", action="store_true", help="Зберігати logcat")


@pytest.fixture(scope="session")
def credentials(request):
    return {
        "phone": request.config.getoption("--phone"),
        "password": request.config.getoption("--password"),
    }


@pytest.fixture(scope="function")
def driver(request):
    print("[INFO] Стартує Appium-сесія...")

    apk_path = os.path.join(os.getcwd(), "app", "abmloyalty.apk")
    if not os.path.exists(apk_path):
        raise FileNotFoundError(f"❌ APK не знайдено за шляхом: {apk_path}")

    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "R5CX42NB02X"
    options.app = apk_path
    options.automation_name = "UiAutomator2"
    options.app_package = "com.abmloyalty"
    options.app_activity = ".MainActivity"
    options.app_wait_activity = "*"
    options.auto_grant_permissions = True
    options.no_reset = False

    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    driver.implicitly_wait(5)

    # Запис відео якщо треба
    if request.config.getoption("--capture-video"):
        driver.start_recording_screen()

    print(f"[INFO] Поточна Activity: {driver.current_activity}")
    return driver


@pytest.fixture(scope="function")
def login_user(driver, credentials):
    login_page = LoginPage(driver)
    print("[INFO] Починаємо логін...")

    login_page.enter_phone(credentials["phone"])
    try:
        driver.hide_keyboard()
        print("[INFO] Ховаємо клавіатуру після введення номеру")
    except:
        print("[INFO] Клавіатура вже прихована або не з'являлась")

    login_page.tap_next()
    login_page.enter_password(credentials["password"])
    login_page.tap_login()

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Профіль"))
    )
    print("[INFO] Успішний логін — є 'Профіль'")
    return driver


@pytest.fixture(scope="session", autouse=True)
def allure_env():
    env_dir = "allure-results"
    os.makedirs(env_dir, exist_ok=True)
    with open(os.path.join(env_dir, "environment.properties"), "w") as f:
        f.write("Device=Samsung S23 FE\n")
        f.write("Platform=Android 14\n")
        f.write("Env=DEV\n")




@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("login_user") or item.funcargs.get("driver")
        if not driver:
            return

        screenshot_dir = os.path.join(os.getcwd(), "screenshots")
        os.makedirs(screenshot_dir, exist_ok=True)

        ts = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        name = f"{item.name}_{ts}"

        # Screenshot
        png_path = os.path.join(screenshot_dir, f"{name}.png")
        driver.save_screenshot(png_path)
        allure.attach.file(png_path, name=name, attachment_type=allure.attachment_type.PNG)

        # Page source
        xml_path = os.path.join(screenshot_dir, f"{name}_source.xml")
        with open(xml_path, "w", encoding="utf-8") as f:
            f.write(driver.page_source)
        allure.attach.file(xml_path, name=f"{name}_source", attachment_type=allure.attachment_type.XML)

        # Logcat
        if item.config.getoption("--capture-logcat"):
            logs = driver.get_log("logcat")
            log_path = os.path.join(screenshot_dir, f"{name}_logcat.txt")
            with open(log_path, "w", encoding="utf-8") as f:
                f.write("\n".join([l.get("message", "") for l in logs]))
            allure.attach.file(log_path, name=f"{name}_logcat", attachment_type=allure.attachment_type.TEXT)

        # Video
        if item.config.getoption("--capture-video"):
            video_raw = driver.stop_recording_screen()
            video_path = os.path.join(screenshot_dir, f"{name}.mp4")
            with open(video_path, "wb") as f:
                f.write(base64.b64decode(video_raw))
            allure.attach.file(video_path, name=f"{name}_video", attachment_type=allure.attachment_type.MP4)

