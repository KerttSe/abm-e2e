import pytest
import time
from pages.profile_page import ProfilePage


@pytest.mark.usefixtures("login_user")
class TestProfile:

    def test_full_profile_flow(self, login_user):
        profile = ProfilePage(login_user)

        # 1. Відкриваємо вкладку профілю
        profile.open_profile_tab()

        # 2. Запросити друга → Mobile → Ввести рандомний номер → Відправити → Назад
        profile.tap_invite_friend()
        for _ in range(2):
            try:
                profile.tap_mobile_invite()
                break
            except Exception as e:
                print(f"[WARN] Проблема з Mobile Invite: {e}")
                time.sleep(1)
        profile.enter_random_phone_and_send_invite()
        profile.tap_back_from_invite()

        # 3. Магазини → перевірка переходу → назад
        profile.open_shops()
        time.sleep(1)
        login_user.press_keycode(4)
        print("[INFO] Повернулись назад з 'Магазинів'")

        # 4. Опитування — проходимо перше доступне з оцінкою 5
        profile.fill_first_available_survey(rating_index=6)

        # 5. Редагування персональних даних → Вставка адреси → Зберегти
        #profile.tap_edit_personal_data()
        #profile.scroll_to_address_input()
        #profile.fill_address()
        

        # 6. Налаштування → Мова застосунку → English → назад
        profile.open_settings()
        profile.open_language_settings()
        profile.choose_language("Українська")
        login_user.press_keycode(4)  # Назад після вибору мови

        # 7. Логаут
        profile.logout()
        print("[INFO] Завершено тестовий сценарій профілю")