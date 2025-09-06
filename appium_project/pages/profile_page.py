from appium.webdriver.common.appiumby import AppiumBy as By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time
import random


class ProfilePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # --- Універсальні дії ---

    def wait_and_click(self, locator):
        el = self.wait.until(EC.element_to_be_clickable(locator))
        el.click()
        return el

    def find_and_send_keys(self, locator, text):
        el = self.wait.until(EC.presence_of_element_located(locator))
        el.send_keys(text)
        return el

    # --- Основні дії профілю ---

    def open_profile_tab(self):
        self.wait_and_click((By.ACCESSIBILITY_ID, "Профіль"))
        print("[INFO] Відкрили вкладку 'Профіль'")

    def open_shops(self):
        self.wait_and_click((By.XPATH, '//android.widget.TextView[@text="Магазини"]'))
        print("[INFO] Відкрили 'Магазини'")

    def open_survey(self):
        self.wait_and_click((By.XPATH, '//android.widget.TextView[@text="Опитування"]'))
        print("[INFO] Відкрили 'Опитування'")

    def tap_invite_friend(self):
        self._scroll_to_text("Запросити друга")
        self.wait_and_click((By.XPATH, '//android.widget.TextView[@text="Запросити друга"]'))
        print("[INFO] Відкрили 'Запросити друга'")

    def tap_mobile_invite(self):
        self.wait_and_click((By.XPATH, '//android.view.ViewGroup[@content-desc="Mobile"]'))
        print("[INFO] Натиснули на іконку 'Mobile'")

    def enter_random_phone_and_send_invite(self):
        timestamp = int(time.time()) % 10000000  # Унікальні останні 7 цифр
        phone = "066" + str(timestamp)

        try:
            print("[DEBUG] Спроба знайти поле через XPATH...")
            input_field = self.wait.until(
                EC.presence_of_element_located(
                    (By.XPATH, '//android.widget.EditText[@resource-id="phoneInput"]')
                )
            )
            input_field.click()
            input_field.clear()
            input_field.send_keys(phone)
            print(f"[INFO] Ввели випадковий номер: {phone}")
        except TimeoutException:
            print("[WARN] XPATH не спрацював — fallback через CLASS_NAME")
            try:
                inputs = self.wait.until(
                    EC.presence_of_all_elements_located((By.CLASS_NAME, "android.widget.EditText"))
                )
                if inputs:
                    inputs[-1].click()
                    inputs[-1].clear()
                    inputs[-1].send_keys(phone)
                    print(f"[INFO] Fallback: ввели номер у останнє поле: {phone}")
                else:
                    raise Exception("Поле вводу не знайдено взагалі")
            except Exception as e:
                print(f"[ERROR] Не вдалося ввести номер: {e}")
                raise Exception("❌ Не вдалося ввести номер телефону")

        try:
            self.driver.hide_keyboard()
            print("[INFO] Сховали клавіатуру")
        except Exception:
            print("[WARN] Клавіатура вже прихована або неактивна")

        self.wait_and_click((By.ANDROID_UIAUTOMATOR,
            'new UiSelector().text("Відправити запрошення")'
        ))
        print("[INFO] Натиснули кнопку 'Відправити запрошення'")

        # Перевірка помилки після спроби
        time.sleep(1)
        try:
            self.driver.find_element(By.XPATH, '//android.widget.TextView[contains(@text, "Неможливо створити запрошення")]')
            print("[WARN] Отримано повідомлення про помилку запрошення — номер вже використовувався або невалідний")
            self.driver.press_keycode(4)
            return
        except:
            print("[INFO] Запрошення пройшло без помилок")

    def tap_back_from_invite(self):
        time.sleep(1)
        try:
            self.driver.find_element(
                By.ANDROID_UIAUTOMATOR,
                'new UiSelector().className("com.horcrux.svg.SvgView").instance(9)'
            ).click()
            print("[INFO] Натиснули кнопку ❌ для закриття запрошення")
        except Exception as e:
            print(f"[WARN] Не вдалося знайти і натиснути кнопку ❌: {e}")
            self.driver.press_keycode(4)
            print("[INFO] fallback: Повернулись назад зі сторінки 'Запросити друга'")


    def fill_first_available_survey(self, rating_index: int = 4):
        self.open_survey()
        time.sleep(1)
        try:
            cards = self.driver.find_elements(
                By.XPATH,
                '//android.view.ViewGroup[contains(@content-desc,"Оцініть") or contains(@content-desc,"Допоможіть")]'
            )
            if not cards:
                print("[INFO] Опитувань немає — повертаємось назад")
                self.driver.press_keycode(4)
                return

            cards[0].click()
            print("[INFO] Відкрили першу форму оцінки")
            time.sleep(1)
            rating_xpath = f'(//android.view.ViewGroup[contains(@class, "ViewGroup")])[{rating_index + 1}]'
            self.driver.find_element(By.XPATH, rating_xpath).click()
            print(f"[INFO] Вибрали оцінку #{rating_index + 1}")

            self.wait_and_click((By.XPATH, '//android.widget.TextView[@text="Підтвердити"]'))
            print("[INFO] Натиснули 'Підтвердити'")
        except Exception as e:
            print(f"[ERROR] Проблема з опитуванням: {e}")
            self.driver.press_keycode(4)

    def open_settings(self):
        self.handle_popups()
        time.sleep(0.5)
        self._scroll_to_desc("Налаштування")
        time.sleep(0.5)
        self._scroll_to_desc("Налаштування")
        self.wait_and_click((By.XPATH, '//android.view.ViewGroup[@content-desc="Налаштування"]'))
        print("[INFO] Відкрили 'Налаштування'")

    def open_language_settings(self):
        self._scroll_to_text("Мова застосунку")
        self.wait_and_click((By.XPATH, '//android.widget.TextView[@text="Мова застосунку"]'))
        print("[INFO] Відкрили 'Мова застосунку'")

    def choose_language(self, language: str):
        selectors = {
            "English": 'new UiSelector().description("English")',
            "ქართული": 'new UiSelector().description("ქართული")',
            "Українська": 'new UiSelector().description("Українська")',
            "Româna": 'new UiSelector().text("Româna")',
            "Русский": 'new UiSelector().text("Русский")'
        }
        if language not in selectors:
            raise Exception(f"[ERROR] Мова '{language}' не підтримується")
        self.driver.find_element(By.ANDROID_UIAUTOMATOR, selectors[language]).click()
        print(f"[INFO] Вибрана мова: {language}")

    def logout(self):
        self._scroll_to_desc("Вийти")
        try:
            self.wait_and_click((By.XPATH, '//android.view.ViewGroup[@content-desc="Вийти"]'))
        except TimeoutException:
            print("[WARN] Повторно пробуємо знайти 'Вийти'")
            self._scroll_to_desc("Вийти")
            self.wait_and_click((By.XPATH, '//android.view.ViewGroup[@content-desc="Вийти"]'))

        self.wait_and_click((By.XPATH, '//android.widget.TextView[@text="Так"]'))
        print("[INFO] Підтверджено вихід")

    def handle_popups(self):
        for popup_text in ["X", "Не зараз"]:
            try:
                self.driver.find_element(By.XPATH, f'//android.widget.TextView[@text="{popup_text}"]').click()
                print(f"[INFO] Закрили попап через '{popup_text}'")
                time.sleep(1)
            except Exception:
                pass
        try:
            self.driver.find_element(
                By.ID, 'com.android.permissioncontroller:id/permission_allow_button'
            ).click()
            print("[INFO] Надали дозвіл у системному попапі")
        except Exception:
            pass

    def _scroll_to_text(self, text):
        try:
            self.driver.find_element(
                By.ANDROID_UIAUTOMATOR,
                f'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().text("{text}"))'
            )
            print(f"[INFO] Проскролили до тексту '{text}'")
        except Exception:
            print(f"[WARN] Не вдалося проскролити до тексту '{text}'")

    def _scroll_to_desc(self, desc):
        try:
            self.driver.find_element(
                By.ANDROID_UIAUTOMATOR,
                f'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().description("{desc}"))'
            )
            print(f"[INFO] Проскролили до description '{desc}'")
        except Exception:
            print(f"[WARN] Не вдалося проскролити до description '{desc}'")

    def tap_edit_personal_data(self):
        self._scroll_to_text("Редагувати персональні дані")
        self.wait_and_click((By.XPATH, '//android.widget.TextView[@text="Редагувати персональні дані"]'))
        print("[INFO] Відкрили 'Редагувати персональні дані'")

    def scroll_to_address_input(self):
        self._scroll_to_text("Адреса")
        print("[INFO] Проскролили до поля 'Адреса'")

    def fill_address(self, address: str = "вул. Шевченка, 12, м. Мукачево, Закарпатська обл."):
        try:
            self._scroll_to_text("Адреса")

            input_field = self.wait.until(
                EC.presence_of_element_located((By.XPATH,
                    '//android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[5]/android.widget.EditText'))
            )
            input_field.click()
            input_field.clear()
            input_field.send_keys(address)
            time.sleep(1)  # Дати час оновитись після вводу
            print(f"[INFO] Ввели адресу: {address}")

        # Після вводу одразу тиснемо Зберегти (на випадок автоскролу)
            self.scroll_to_and_tap_save()

        except Exception as e:
            print(f"[ERROR] Не вдалося ввести адресу: {e}")
        raise RuntimeError(f"❌ Збій при вводі адреси: {e}")




    def scroll_to_and_tap_save(self):
        self._scroll_to_text("Зберегти")
        self.wait_and_click((By.XPATH, '//android.widget.TextView[@text="Зберегти"]'))
        print("[INFO] Натиснули 'Зберегти'")
