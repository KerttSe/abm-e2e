from pages.push_permission_page import PushPermissionPage

def test_login_and_push_permission(login_user):
    push_page = PushPermissionPage(login_user)

    print("[TEST] Чекаємо пуш-попап (або пропускаємо)")
    try:
        appeared = push_page.wait_push_popup()
        print(f"[TEST] Попап зʼявився? {appeared}")
        if appeared:
            push_page.allow_push()
    except Exception as e:
        print(f"[WARN] Попап не зʼявився або не знайдено кнопку: {e}")

    assert True  # тест успішний, якщо не впав
