from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CatalogPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open_catalog_tab(self):
        print("[INFO] Відкриваємо вкладку 'Каталог'")
        self.driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().description("Каталог")'
        ).click()

    def click_all_button(self):
        print("[INFO] Натискаємо 'Всі'")
        self.wait.until(EC.element_to_be_clickable((
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().text("Всі")'
        ))).click()

    def scroll_categories_to_bottom(self):
        print("[INFO] Скролимо список категорій донизу")
        self.driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiScrollable(new UiSelector().scrollable(true)).flingToEnd(5)'
        )

    def go_back(self):
        print("[INFO] Натискаємо 'Назад'")
        self.driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().className("com.horcrux.svg.PathView").instance(0)'
        ).click()
