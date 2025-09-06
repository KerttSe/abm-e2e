from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time


class ShopPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    # ---------- Модалка вибору магазину ----------
    def tap_current_shop(self):
        """
        Відкриває модалку вибору магазина.
        Спочатку пробуємо по resource-id 'openSelectModal',
        якщо ні — fallback на другу Svg-іконку.
        """
        try:
            self.wait.until(EC.element_to_be_clickable((
                AppiumBy.ACCESSIBILITY_ID,
                ""  # content-desc адреси активного магазину
            )))
        except:
            pass

        try:
            self.driver.find_element(
                AppiumBy.ID, "openSelectModal"
            ).click()
        except Exception:
            icons = self.driver.find_elements(AppiumBy.CLASS_NAME, "com.horcrux.svg.SvgView")
            if len(icons) > 1:
                icons[1].click()
            else:
                raise Exception("❌ Не знайдено іконку для відкриття модалки магазинів")
        print("[INFO] Натиснуто на іконку поточного магазину")

    def wait_for_shop_modal(self):
        self.wait.until(EC.presence_of_element_located((
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().textContains("Обрати магазин")'
        )))
        print("[INFO] Модалка з магазинами зʼявилась")

    # ---------- Видалення ----------
    def _shop_rows(self):
        rows = self.driver.find_elements(
            AppiumBy.XPATH,
            '//android.widget.ScrollView//android.view.ViewGroup['
            'descendant::android.widget.TextView[@text="Ви можете додати від 1 до 3 магазинів:"]'
            ']/following-sibling::android.view.ViewGroup'
        )
        rows = [r for r in rows if r.get_attribute("content-desc")]
        return rows

    def _trash_in_row(self, row):
        return row.find_element(
            AppiumBy.XPATH,
            './/android.view.ViewGroup[starts-with(@resource-id, "removeShopButton-")]'
        )

    def _confirm_delete_dialog(self):
        btn = self.wait.until(EC.element_to_be_clickable((
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().textContains("Так, видалити")'
        )))
        btn.click()
        print("[INFO] Підтвердили видалення")

    def tap_trash_for_row(self, index=1):
        rows = self._shop_rows()
        if not rows:
            raise AssertionError("Список магазинів порожній — нічого видаляти")
        if index >= len(rows):
            raise AssertionError(f"Немає рядка #{index+1} для видалення (є лише {len(rows)})")
        self._trash_in_row(rows[index]).click()
        print(f"[INFO] Натиснули кошик у рядку #{index+1}")

    def tap_confirm_delete(self):
        try:
            btn = self.wait.until(EC.element_to_be_clickable((
                AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().textContains("Так, видалити")'
            )))
        except TimeoutException:
            btn = self.wait.until(EC.element_to_be_clickable((
                AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().text("Так")'
            )))
        btn.click()
        print("[INFO] Підтвердили видалення")

        try:
            self.wait.until(EC.invisibility_of_element_located((
                AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().textContains("Так, видалити")'
            )))
        except TimeoutException:
            self.wait.until(EC.invisibility_of_element_located((
                AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().text("Так")'
            )))

    def remove_additional_shop_if_needed(self):
        rows_before = self._shop_rows()
        print(f"[INFO] Знайдено {len(rows_before)} магазин(и)")

        if len(rows_before) <= 1:
            print("[INFO] Додаткових магазинів немає — видаляти нічого")
            return

        try:
            print("[INFO] Тиснемо кошик у картці #2")
            self._trash_in_row(rows_before[1]).click()
            self._confirm_delete_dialog()
            self.wait.until(lambda d: len(self._shop_rows()) == len(rows_before) - 1)
            print(f"[INFO] Видалили магазин: було {len(rows_before)}, стало {len(self._shop_rows())}")
        except Exception as e:
            print(f"[ERROR] Помилка при видаленні магазину: {e}")
            raise

    # ---------- Додавання ----------
    def tap_add_shop(self):
        self.wait.until(EC.element_to_be_clickable((
            AppiumBy.ACCESSIBILITY_ID, "Додати магазин"
        ))).click()
        print("[INFO] Натиснули 'Додати магазин'")

    def tap_any_map_marker(self):
        try:
            search_input = self.wait.until(EC.presence_of_element_located((
                AppiumBy.XPATH, '//android.widget.EditText[@hint="Пошук..." or @text="Пошук..." or @focused="true"]'
            )))
            search_input.click()
            search_input.clear()
            search_input.send_keys("київ")
            print("[INFO] Ввели 'київ' у поле пошуку")
            try:
                self.driver.hide_keyboard()
            except:
                pass

            first_result = self.wait.until(EC.element_to_be_clickable((
                AppiumBy.XPATH, '(//android.widget.ScrollView//android.view.ViewGroup[@clickable="true"])[1]'
            )))
            first_result.click()
            print("[INFO] Натиснули на перший результат у списку")

        except TimeoutException:
            raise Exception("❌ Не вдалося знайти поле пошуку або результати")

    def confirm_shop_selection(self):
        try:
            btn = self.wait.until(EC.element_to_be_clickable((
                AppiumBy.ACCESSIBILITY_ID, "Обрати"
            )))
        except TimeoutException:
            btn = self.wait.until(EC.element_to_be_clickable((
                AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().text("Обрати")'
            )))
        btn.click()
        print("[INFO] Натиснули 'Обрати'")

        try:
            self.wait.until(EC.invisibility_of_element_located((
                AppiumBy.ACCESSIBILITY_ID, "Обрати"
            )))
        except TimeoutException:
            self.wait.until(EC.invisibility_of_element_located((
                AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Обрати")'
            )))
        print("[INFO] Вибір магазину підтверджено")
