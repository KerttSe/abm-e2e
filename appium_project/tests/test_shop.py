import time
from pages.ShopPage import ShopPage
from selenium.common.exceptions import TimeoutException


def test_switch_shop(login_user):
    shop_page = ShopPage(login_user)

    print("[TEST] Відкриваємо модалку магазинів")
    shop_page.tap_current_shop()

    try:
        shop_page.wait_for_shop_modal()
    except TimeoutException:
        print("[ERROR] Модалка магазинів не зʼявилась — тест зупинено")
        assert False, "Модалка не зʼявилась"

    shop_page.remove_additional_shop_if_needed()

    print("[TEST] Додаємо новий магазин")
    shop_page.tap_add_shop()

    print("[TEST] Обираємо магазин на мапі через пошук")
    shop_page.tap_any_map_marker()

    print("[TEST] Підтверджуємо вибір магазину")
    shop_page.confirm_shop_selection()

    print("[SUCCESS] Магазин успішно змінено")
    try:
        shop_page.tap_confirm_delete()
    except Exception as e:
        print(f"[ERROR] Не вдалося підтвердити видалення магазину: {e}")
        assert False, "Не вдалося підтвердити видалення магазину"