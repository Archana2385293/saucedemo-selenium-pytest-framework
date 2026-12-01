from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    SORT_DROPDOWN = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def title(self):
        return self.text_of(self.TITLE)

    def product_names(self):
        return [e.text for e in self.find_all(self.ITEM_NAMES)]

    def product_prices(self):
        return [float(e.text.replace("$", "")) for e in self.find_all(self.ITEM_PRICES)]

    def sort_by(self, visible_text):
        Select(self.find(self.SORT_DROPDOWN)).select_by_visible_text(visible_text)

    @staticmethod
    def _add_button(product_name):
        slug = product_name.lower().replace(" ", "-")
        return (By.ID, f"add-to-cart-{slug}")

    @staticmethod
    def _remove_button(product_name):
        slug = product_name.lower().replace(" ", "-")
        return (By.ID, f"remove-{slug}")

    def add_to_cart(self, product_name):
        self.click(self._add_button(product_name))

    def remove_from_cart(self, product_name):
        self.click(self._remove_button(product_name))

    def cart_count(self):
        if not self.driver.find_elements(*self.CART_BADGE):
            return 0
        return int(self.text_of(self.CART_BADGE))

    def open_cart(self):
        self.click(self.CART_LINK)

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
