import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

BACKPACK = "Sauce Labs Backpack"
ONESIE = "Sauce Labs Onesie"


def _go_to_checkout_form(driver, inventory_page, *products):
    for product in products:
        inventory_page.add_to_cart(product)
    inventory_page.open_cart()
    CartPage(driver).checkout()
    return CheckoutPage(driver)


@pytest.mark.smoke
def test_end_to_end_purchase(driver, inventory_page):
    checkout = _go_to_checkout_form(driver, inventory_page, BACKPACK)
    checkout.fill_details("Archana", "Goud", "500081")
    checkout.finish()
    assert checkout.confirmation_message() == "Thank you for your order!"


@pytest.mark.regression
def test_order_total_matches_subtotal_plus_tax(driver, inventory_page):
    checkout = _go_to_checkout_form(driver, inventory_page, BACKPACK, ONESIE)
    checkout.fill_details("Archana", "Goud", "500081")

    # Backpack 29.99 + Onesie 7.99
    assert checkout.subtotal() == pytest.approx(37.98)
    assert checkout.total() == pytest.approx(checkout.subtotal() + checkout.tax(), abs=0.01)


@pytest.mark.negative
@pytest.mark.parametrize(
    "first, last, postal, expected_error",
    [
        ("", "", "", "First Name is required"),
        ("Archana", "", "", "Last Name is required"),
        ("Archana", "Goud", "", "Postal Code is required"),
    ],
    ids=["no-details", "no-last-name", "no-postal-code"],
)
def test_checkout_form_validation(driver, inventory_page, first, last, postal, expected_error):
    checkout = _go_to_checkout_form(driver, inventory_page, BACKPACK)
    checkout.fill_details(first, last, postal)
    assert expected_error in checkout.error_message()
