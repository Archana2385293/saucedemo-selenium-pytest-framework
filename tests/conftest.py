import os
from datetime import datetime

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils import config


def _build_driver():
    if config.BROWSER == "firefox":
        options = FirefoxOptions()
        if config.HEADLESS:
            options.add_argument("-headless")
        return webdriver.Firefox(options=options)

    options = ChromeOptions()
    options.add_argument("--window-size=1440,900")
    options.add_argument("--disable-notifications")
    # Stops the Chrome password-leak popup from covering the page
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    if config.HEADLESS:
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(options=options)


@pytest.fixture
def driver():
    drv = _build_driver()
    drv.implicitly_wait(0)  # explicit waits only, no mixing
    yield drv
    drv.quit()


@pytest.fixture
def login_page(driver):
    return LoginPage(driver).open()


@pytest.fixture
def inventory_page(driver, login_page):
    """A logged-in standard user sitting on the products page."""
    login_page.login(config.STANDARD_USER, config.PASSWORD)
    return InventoryPage(driver)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Save a screenshot whenever a test fails, so failures are easy to debug."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv:
            os.makedirs("screenshots", exist_ok=True)
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            drv.save_screenshot(f"screenshots/{item.name}_{stamp}.png")
