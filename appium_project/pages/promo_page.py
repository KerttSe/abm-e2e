from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class PromoPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def tap_all_promos_button(self):
        """Натискає кнопку 'Всі' в секції Акції, чекаючи перед цим заголовок"""
        # Чекаємо появу секції "Акції"
        WebDriverWait(self.driver, 20).until(
            EC.presence_of_element_located(
                (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Акції")')
            )
        )
        # Додаткове очікування для стабільності
        time.sleep(2)

        # Натискаємо кнопку "Всі"
        all_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Всі").instance(0)')
            )
        )
        all_button.click()

    def is_all_promos_screen_opened(self):
        """Перевіряє, чи відкрився повний список акцій"""
        return self.wait.until(
            EC.presence_of_element_located(
                (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("Акція")')
            )
        )

    def first_promo_card_is_visible(self):
        """Перевіряє наявність першої картки з акцією"""
        try:
            return self.wait.until(
                EC.presence_of_element_located(
                    (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("знижки")')
                )
            )
        except:
            self.driver.save_screenshot("first_promo_card_fail.png")
            raise

    def tap_back(self):
        """Повертається назад з екрану акцій"""
        self.driver.back()

    def is_main_promos_section_visible(self):
        """Перевіряє, що повернулися на головний екран з секцією Акції"""
        return self.wait.until(
            EC.presence_of_element_located(
                (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Акції")')
            )
        )
