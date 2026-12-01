import pytest
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from utils import config

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"
ONESIE = "Sauce Labs Onesie"

PRODUCT_NAME_LINK = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
BACK_TO_PRODUCTS = (By.ID, "back-to-products")
CHECKOUT_CANCEL = (By.ID, "cancel")
RESET_APP_STATE = (By.ID, "reset_sidebar_link")
MENU_BUTTON = (By.ID, "react-burger-menu-btn")


@pytest.mark.regression
def test_product_detail_back_button_returns_to_products(driver, inventory_page):
    page = BasePage(driver)
    page.click(PRODUCT_NAME_LINK)
    assert "inventory-item.html" in driver.current_url

    page.click(BACK_TO_PRODUCTS)
    assert inventory_page.title() == "Products"


@pytest.mark.regression
def test_checkout_overview_total_for_three_items(driver, inventory_page):
    for product in (BACKPACK, BIKE_LIGHT, ONESIE):
        inventory_page.add_to_cart(product)
    inventory_page.open_cart()
    CartPage(driver).checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_details("Archana", "Goud", "500081")

    # 29.99 + 9.99 + 7.99
    assert checkout.subtotal() == pytest.approx(47.97)
    assert checkout.total() == pytest.approx(checkout.subtotal() + checkout.tax(), abs=0.01)


@pytest.mark.regression
def test_cancel_on_checkout_form_returns_to_cart(driver, inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.open_cart()
    CartPage(driver).checkout()

    BasePage(driver).click(CHECKOUT_CANCEL)
    assert "cart.html" in driver.current_url
    assert CartPage(driver).item_names() == [BACKPACK]


@pytest.mark.regression
def test_reset_app_state_clears_the_cart(driver, inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    assert inventory_page.cart_count() == 2

    page = BasePage(driver)
    page.click(MENU_BUTTON)
    page.click(RESET_APP_STATE)
    driver.refresh()
    assert InventoryPage(driver).cart_count() == 0


@pytest.mark.negative
def test_username_is_case_sensitive(login_page):
    login_page.login(config.STANDARD_USER.upper(), config.PASSWORD)
    assert "do not match" in login_page.error_message()
