from appium.webdriver.common.appiumby import AppiumBy as By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    StaleElementReferenceException,
    TimeoutException
)
import time


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def enter_phone(self, phone_number):
        """Вводимо номер телефону (через XPATH + fallback через CLASS_NAME)"""
        for attempt in range(2):
            try:
                print("[DEBUG] Спроба знайти поле через XPATH по resource-id='phoneInput'...")
                input_field = self.wait.until(
                    EC.presence_of_element_located(
                        (By.XPATH, '//android.widget.EditText[@resource-id="phoneInput"]')
                    )
                )
                input_field.click()
                input_field.clear()
                input_field.send_keys(phone_number)
                print(f"[INFO] Ввели номер телефону: {phone_number}")
                return
            except TimeoutException:
                print("[WARN] XPATH не спрацював — fallback через CLASS_NAME")
                try:
                    inputs = self.wait.until(
                        EC.presence_of_all_elements_located((By.CLASS_NAME, "android.widget.EditText"))
                    )
                    if inputs:
                        inputs[-1].click()
                        inputs[-1].clear()
                        inputs[-1].send_keys(phone_number)
                        print(f"[INFO] Fallback: ввели номер у останнє поле: {phone_number}")
                        return
                    else:
                        raise Exception("Поле телефону не знайдено")
                except Exception as e:
                    print(f"[ERROR] Не вдалося ввести номер телефону: {e}")
        raise Exception("❌ Не вдалося ввести номер телефону")

    def tap_next(self):
        """Тапаємо по кнопці 'Далі'"""
        time.sleep(1)
        try:
            next_btn = self.wait.until(EC.element_to_be_clickable((
                By.ANDROID_UIAUTOMATOR, 'new UiSelector().description("Далі")'
            )))
        except TimeoutException:
            print("[WARN] Кнопка не знайдена по description — пробуємо по тексту")
            next_btn = self.wait.until(EC.element_to_be_clickable((
                By.XPATH, '//android.widget.TextView[@text="Далі"]'
            )))
        next_btn.click()
        print("[INFO] Натиснуто 'Далі'")

    def enter_password(self, password):
        """Вводимо пароль"""
        def wait_for_password_input(drv):
            try:
                for el in drv.find_elements(By.CLASS_NAME, "android.widget.EditText"):
                    if el.get_attribute("password") == "true":
                        return el
            except:
                return False
            return False

        try:
            password_input = self.wait.until(wait_for_password_input)
            password_input.send_keys(password)
            print("[INFO] Ввели пароль")
        except Exception as e:
            raise Exception(f"[ERROR] Не вдалося ввести пароль: {e}")

    def tap_login(self):
        """Натискаємо 'Увійти'"""
        try:
            login_btn = self.wait.until(EC.element_to_be_clickable((
                By.ANDROID_UIAUTOMATOR, 'new UiSelector().description("Увійти")'
            )))
        except TimeoutException:
            print("[WARN] Не знайдено по description — пробуємо по класу")
            login_btn = self.wait.until(EC.element_to_be_clickable((
                By.ANDROID_UIAUTOMATOR,
                'new UiSelector().clickable(true).enabled(true).className("android.widget.TextView").instance(0)'
            )))
        login_btn.click()
        print("[INFO] Натиснуто 'Увійти'")

    def is_logged_in(self):
        """Перевіряємо, чи користувач уже залогінений"""
        try:
            return self.wait.until(
                EC.presence_of_element_located(
                    (By.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("Мій баланс")')
                )
            )
        except:
            return False

    def full_login(self, phone: str, password: str):
        """Повний логін із перевіркою наявності сесії"""
        if self.is_logged_in():
            print("[INFO] Користувач уже залогінений — full_login пропущено")
            return
        print("[INFO] Починаємо повний логін...")
        self.enter_phone(phone)
        self.tap_next()
        self.enter_password(password)
        self.tap_login()
