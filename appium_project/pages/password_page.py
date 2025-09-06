from appium.webdriver.common.appiumby import AppiumBy as By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class PasswordPage:
    def __init__(self, driver):
        self.driver = driver

    def enter_password(self, password, retries=3):
        for attempt in range(retries):
            try:
                # Шукаємо всі поля EditText (номер + пароль)
                password_inputs = WebDriverWait(self.driver, 10).until(
                    EC.presence_of_all_elements_located((By.CLASS_NAME, "android.widget.EditText"))
                )
                # Вводимо пароль у друге поле (індекс 1)
                password_input = password_inputs[1]
                password_input.clear()
                password_input.send_keys(password)
                return
            except Exception as e:
                if attempt == retries - 1:
                    raise e
                time.sleep(1)  # зачекати і спробувати знову

    def tap_login(self):
        login_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//android.widget.TextView[@text="Увійти"]'))
        )
        login_button.click()
