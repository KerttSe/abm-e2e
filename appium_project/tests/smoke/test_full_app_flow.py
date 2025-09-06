import pytest
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException
from appium.webdriver.common.appiumby import AppiumBy

from pages.login_page import LoginPage
from pages.password_page import PasswordPage
from pages.profile_page import ProfilePage
from pages.ShopPage import ShopPage
from pages.CatalogPage import CatalogPage
from pages.CardsPage import CardsPage
from pages.promo_page import PromoPage
from pages.push_permission_page import PushPermissionPage

@pytest.mark.e2e
@pytest.mark.usefixtures("driver")
class TestE2EFlow:

    @allure.step("Повний E2E флоу")
    def test_full_flow(self, driver):
        wait = WebDriverWait(driver, 15)
        try:
            # --- Login ---
            with allure.step("Логін користувача"):
                login_page = LoginPage(driver)
                password_page = PasswordPage(driver)
                login_page.enter_phone("0667265917")
                try: driver.hide_keyboard()
                except: pass
                login_page.tap_next()
                password_page.enter_password("12345678aA")
                password_page.tap_login()

            # --- Push permission ---
            with allure.step("Обробка пуш-попапа"):
                push_permission = PushPermissionPage(driver)
                if push_permission.wait_push_popup():
                    push_permission.allow_push()

            # --- Init all pages ОДРАЗУ ---
            profile_page = ProfilePage(driver)
            shop_page = ShopPage(driver)
            catalog_page = CatalogPage(driver)
            cards_page = CardsPage(driver)
            promo_page = PromoPage(driver)

            # --- Каталог ---
            with allure.step("Каталог: перегляд товару"):
                catalog_page.open_catalog_tab()
                catalog_page.click_all_button()
                catalog_page.scroll_categories_to_bottom()
                catalog_page.go_back()

            # --- Картки ---
            with allure.step("Картки: перегляд картки"):
                cards_page.open_cards_tab()
                wait = WebDriverWait(driver, 15)
                cards_page.click_all_button()
                cards_page.go_back_to_cards()
                cards_page.tap_card()
                cards_page.scroll_up_to_back_button()
                cards_page.close_card()

            # --- Повернення на головну ---
            with allure.step("Повернення на головний екран"):
                wait.until(EC.element_to_be_clickable(
                    (By.XPATH, '//android.widget.TextView[@text="Головна"]')
                )).click()

            # --- Акції ---
            with allure.step("Акції: відкриття списку акцій"):
                try:
        # Чекаємо, чи є кнопка "Всі" для акцій (або інший індикатор)
                    all_promos_btn = WebDriverWait(driver, 5).until(EC.presence_of_element_located(
                        (By.XPATH, '//android.widget.TextView[@text="Акції"]')
                    ))
                    all_promos_btn.click()

                    promo_page.first_promo_card_is_visible()
                    promo_page.tap_back()
                    promo_page.is_main_promos_section_visible()
                    print("[INFO] Акції знайдено та перевірено")
                except TimeoutException:
                    print("[WARN] Акції відсутні — пропускаємо цей крок")

            # --- Профіль: вибір магазину ---
            with allure.step("Профіль: вибір магазину"):
                profile_page.open_profile_tab()
                profile_page.open_shops()
                shop_page.tap_any_map_marker()

                # намагаємось підтвердити вибір; якщо кнопки нема — один back
                try:
                    confirm = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((
                        AppiumBy.ANDROID_UIAUTOMATOR,
                        'new UiSelector().textMatches("(?i)(Обрати|Вибрати|Підтвердити)")'
                    )))
                    confirm.click()
                except:
                    driver.back()
                    driver.back()

                # чекаємо, що модалка зникла і знову бачимо вкладку Профіль
                wait.until(EC.presence_of_element_located(
                    (AppiumBy.ACCESSIBILITY_ID, "Профіль")
                ))

            # --- Профіль: зміна мови ---
            with allure.step("Профіль: зміна мови"):
                profile_page.open_settings()
                profile_page.open_language_settings()
                profile_page.choose_language("Українська")
                driver.back()   # вихід з мов
                driver.back()   # вихід з налаштувань
                wait.until(EC.presence_of_element_located(
                    (AppiumBy.ACCESSIBILITY_ID, "Профіль")
                ))

            # --- Профіль: запрошення друга ---
            with allure.step("Профіль: запрошення друга"):
                profile_page.open_profile_tab()
                profile_page.tap_invite_friend()
                profile_page.tap_mobile_invite()
                profile_page.enter_random_phone_and_send_invite()
                profile_page.tap_back_from_invite()
                driver.back()  # повернення з екрана “Запросити друга”

            # --- Logout ---
            with allure.step("Логаут"):
                profile_page.open_profile_tab()
                profile_page.open_settings()
                profile_page.logout()

        except Exception as e:
            allure.attach(driver.get_screenshot_as_png(), "❌ Screenshot on failure", allure.attachment_type.PNG)
            allure.attach(driver.page_source, "📄 Page Source", allure.attachment_type.XML)
            raise
