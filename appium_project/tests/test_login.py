from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException


def test_phone_input_and_next(driver):
    wait = WebDriverWait(driver, 20)

    # 1. Ввести номер телефону
    for _ in range(2):
        try:
            inputs = wait.until(
                EC.presence_of_all_elements_located((By.CLASS_NAME, "android.widget.EditText"))
            )
            inputs[0].clear()
            inputs[0].send_keys("0667265917")
            print("[INFO] Ввели телефон")
            break
        except StaleElementReferenceException:
            print("[WARN] Спроба повторного доступу до поля телефону")
    else:
        raise Exception("Не вдалося ввести номер телефону")

    # 🛠 Приховати клавіатуру
    try:
        driver.hide_keyboard()
    except:
        pass

    # 2. Натиснути кнопку "Далі"
    try:
        next_btn = wait.until(EC.element_to_be_clickable((
            By.ANDROID_UIAUTOMATOR, 'new UiSelector().description("Далі")'
        )))
        next_btn.click()
        print("[INFO] Натиснуто 'Далі'")
    except Exception as e:
        raise Exception(f"[ERROR] Не вдалося натиснути 'Далі': {e}")

    # 3. Очікування появи поля з паролем
    def wait_for_password_input(drv):
        try:
            for el in drv.find_elements(By.CLASS_NAME, "android.widget.EditText"):
                if el.get_attribute("password") == "true":
                    return el
        except:
            return False
        return False

    password_input = wait.until(wait_for_password_input)

    # 4. Ввести пароль
    try:
        password_input.send_keys("12345678aA")
        print("[INFO] Ввели пароль")
    except StaleElementReferenceException:
        raise Exception("[ERROR] Поле для пароля стало недійсним")

    # 5. Натиснути кнопку "Увійти"
    try:
        login_btn = wait.until(EC.element_to_be_clickable((
            By.ANDROID_UIAUTOMATOR, 'new UiSelector().description("Увійти")'
        )))
    except:
        login_btn = wait.until(EC.element_to_be_clickable((
            By.ANDROID_UIAUTOMATOR,
            'new UiSelector().clickable(true).enabled(true).className("android.widget.TextView").instance(0)'
        )))

    login_btn.click()
    print("[INFO] Натиснуто 'Увійти'")
