from appium.webdriver.common.appiumby import AppiumBy as By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class PushPermissionPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def wait_push_popup(self, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(
                    (By.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("Дозволити")')
                )
            )
            print("[INFO] Push-попап зʼявився.")
            return True
        except:
            print("[INFO] Push-попап не зʼявився — продовжуємо без нього.")
            return False

    def allow_push(self):
        try:
            allow_btn = self.driver.find_element(
                By.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("Дозволити")'
            )
            allow_btn.click()
            print("[INFO] Натиснули 'Дозволити'")
        except Exception as e:
            print(f"[WARN] Не вдалося натиснути 'Дозволити': {e}")


