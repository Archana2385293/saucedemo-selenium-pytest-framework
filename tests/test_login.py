import pytest

from pages.inventory_page import InventoryPage
from utils import config


@pytest.mark.smoke
def test_valid_login_lands_on_products_page(driver, login_page):
    login_page.login(config.STANDARD_USER, config.PASSWORD)
    inventory = InventoryPage(driver)
    assert inventory.title() == "Products"
    assert "inventory.html" in driver.current_url


@pytest.mark.negative
def test_locked_out_user_cannot_login(login_page):
    login_page.login(config.LOCKED_USER, config.PASSWORD)
    assert "locked out" in login_page.error_message().lower()


@pytest.mark.negative
@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("", "", "Username is required"),
        (config.STANDARD_USER, "", "Password is required"),
        ("", config.PASSWORD, "Username is required"),
        (config.STANDARD_USER, "wrong_password", "do not match"),
        ("not_a_user", config.PASSWORD, "do not match"),
    ],
    ids=["both-empty", "no-password", "no-username", "wrong-password", "unknown-user"],
)
def test_invalid_login_shows_error(login_page, username, password, expected_error):
    login_page.login(username, password)
    assert expected_error in login_page.error_message()


@pytest.mark.regression
def test_logout_returns_to_login_page(driver, inventory_page):
    inventory_page.logout()
    assert driver.current_url.rstrip("/") == config.BASE_URL


@pytest.mark.negative
def test_direct_url_access_without_login_is_blocked(driver, login_page):
    driver.get(f"{config.BASE_URL}/inventory.html")
    assert "You can only access '/inventory.html' when you are logged in" in login_page.error_message()
