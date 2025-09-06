import time
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    StaleElementReferenceException,
    TimeoutException
)

class CardsPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open_cards_tab(self):
        print("[INFO] Відкриваємо вкладку 'Картки'")
        self.driver.find_element(
            AppiumBy.XPATH,
            '//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout'
            '/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup'
            '/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup[2]'
            '/android.view.ViewGroup[2]/android.view.ViewGroup[3]/com.horcrux.svg.SvgView'
        ).click()

    def click_all_button(self):
        print("[INFO] Натискаємо кнопку 'Всі'")
        locator = (AppiumBy.XPATH, '//android.widget.TextView[@text="Всі"]')
        for attempt in range(3):
            try:
                btn = WebDriverWait(self.driver, 3).until(EC.element_to_be_clickable(locator))
                btn.click()
                return
            except StaleElementReferenceException:
                print(f"[WARN] 'Всі' зник/оновився — спроба {attempt+1}/3...")
            except TimeoutException:
                if attempt == 2:
                    raise

    def go_back_to_cards(self):
        print("[INFO] Натискаємо кнопку 'Назад'")
        back_button = self.wait.until(EC.element_to_be_clickable((
            AppiumBy.XPATH,
            '//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout'
            '/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup'
            '/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup'
            '/android.view.ViewGroup[1]/android.view.ViewGroup[1]/com.horcrux.svg.SvgView/com.horcrux.svg.GroupView'
            '/com.horcrux.svg.GroupView/com.horcrux.svg.PathView'
        )))
        back_button.click()
        time.sleep(1)


    def tap_card(self):
        print("[INFO] Тапаємо по картці")
        card = self.wait.until(
            EC.presence_of_element_located((
                AppiumBy.XPATH,
                '//android.view.ViewGroup[@content-desc="2008804024848"]/android.view.ViewGroup[2]'
                '/com.horcrux.svg.SvgView/com.horcrux.svg.GroupView/com.horcrux.svg.PathView'
            ))
        )
        card.click()

    def close_card(self):
        print("[INFO] Закриваємо картку")
        back_button = self.wait.until(
            EC.presence_of_element_located((
                AppiumBy.XPATH,
                '//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout'
                '/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup'
                '/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup'
                '/android.view.ViewGroup/android.view.ViewGroup/com.horcrux.svg.SvgView/com.horcrux.svg.GroupView'
                '/com.horcrux.svg.GroupView/com.horcrux.svg.PathView'
            ))
        )
        back_button.click()

    def scroll_up_to_back_button(self):
        print("[INFO] Свайпуємо вгору до кнопки 'Назад'")
        self.driver.swipe(start_x=500, start_y=800, end_x=500, end_y=200, duration=800)
        time.sleep(1)

    def close_card(self):
        print("[INFO] Закриваємо картку")
        close_btn = self.wait.until(
            EC.element_to_be_clickable((
                AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().className("com.horcrux.svg.SvgView").instance(1)'
        ))
    )
        close_btn.click()
        print("[INFO] Натиснуто на хрестик для закриття картки")
