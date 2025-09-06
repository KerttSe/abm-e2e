from pages.promo_page import PromoPage


def test_open_all_promos(login_user):
    promo_page = PromoPage(login_user)

    # Клік по "Всі"
    promo_page.tap_all_promos_button()

    # Перевірка відкритої сторінки з акціями
    assert promo_page.is_all_promos_screen_opened(), "Сторінка з акціями не відкрилась"

    # Перевірка першої картки
    assert promo_page.first_promo_card_is_visible(), "Картка з акцією не знайдена"

    # Назад
    promo_page.tap_back()

    # Перевірка, що ми повернулись до головної секції Акцій
    assert promo_page.is_main_promos_section_visible(), "Не повернулись на головну секцію Акцій"

