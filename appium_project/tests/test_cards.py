from pages.CardsPage import CardsPage


def test_open_and_interact_with_card(login_user):
    cards = CardsPage(login_user)

    cards.open_cards_tab()
    cards.click_all_button()
    cards.go_back_to_cards()
    cards.tap_card()
    cards.close_card()
