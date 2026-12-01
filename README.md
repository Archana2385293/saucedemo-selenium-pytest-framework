# SauceDemo Selenium + Pytest Automation Framework

UI test automation for the public demo shop [saucedemo.com](https://www.saucedemo.com), written in **Python** with **Selenium WebDriver** and **Pytest**, using the Page Object Model.

This is a practice project. It uses only the public demo site and its published demo credentials.

## What is covered

| Area | Scenarios |
|------|-----------|
| Login | valid login, locked-out user, 5 invalid-input combinations, logout, direct URL access without login |
| Inventory | product count, sorting by name and price (both directions) |
| Cart | add one or many items, cart badge count, remove item, cart persists on navigation |
| Checkout | end-to-end purchase, subtotal + tax = total, form validation errors |

## Project structure

```
pages/        Page objects (BasePage, Login, Inventory, Cart, Checkout)
tests/        Test cases + conftest.py (driver and login fixtures, screenshot on failure)
utils/        Config (base URL, browser, timeouts, demo credentials)
.github/      GitHub Actions workflow (smoke tests on every push)
pytest.ini    Markers and HTML report settings
```

## How it works

- **Page Object Model**: locators and actions live in pages/, tests only describe behaviour.
- **Explicit waits only**: no time.sleep, no mixing implicit and explicit waits.
- **Fixtures**: driver, login_page, and inventory_page (already logged in) keep tests short.
- **Markers**: smoke, regression, negative to run the right slice.
- **Failure screenshots**: saved to screenshots/ automatically when a test fails.
- **HTML report**: generated at reports/report.html after every run.

## Setup

```bash
git clone https://github.com/Archana2385293/saucedemo-selenium-pytest-framework.git
cd saucedemo-selenium-pytest-framework
python -m venv venv
venv\Scripts\activate        # Windows (on Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
```

Requires Google Chrome. Selenium 4 downloads the matching driver automatically.

## Running the tests

```bash
pytest                       # everything
pytest -m smoke              # quick checks
pytest -m "regression or negative"
pytest tests/test_login.py   # one file
pytest -n 3                  # in parallel (pytest-xdist)
```

Options through environment variables:

```bash
HEADLESS=true pytest         # no browser window
BROWSER=firefox pytest
BASE_URL=https://www.saucedemo.com pytest
```

## Continuous integration

.github/workflows/tests.yml runs the smoke tests in headless Chrome on every push and uploads the report as an artifact.

## Author

Archana Goud, QA Automation Engineer, Hyderabad.
[LinkedIn](https://www.linkedin.com/in/archana-goud-7697111ab/)
