
from pages.CatalogPage import CatalogPage


def test_open_and_scroll_catalog(login_user):
    catalog = CatalogPage(login_user)

    catalog.open_catalog_tab()
    catalog.click_all_button()
    catalog.scroll_categories_to_bottom()
    catalog.go_back()
