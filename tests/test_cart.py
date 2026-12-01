import pytest

from pages.cart_page import CartPage

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"


@pytest.mark.smoke
def test_add_single_item_updates_cart_badge(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    assert inventory_page.cart_count() == 1


@pytest.mark.regression
def test_add_multiple_items_shows_them_in_cart(driver, inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    assert inventory_page.cart_count() == 2

    inventory_page.open_cart()
    assert sorted(CartPage(driver).item_names()) == sorted([BACKPACK, BIKE_LIGHT])


@pytest.mark.regression
def test_remove_item_from_inventory_page(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.remove_from_cart(BACKPACK)
    assert inventory_page.cart_count() == 0


@pytest.mark.regression
def test_cart_keeps_items_after_page_navigation(driver, inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.open_cart()
    driver.back()
    assert inventory_page.cart_count() == 1
