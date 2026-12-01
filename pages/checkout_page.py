from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    SUBTOTAL = (By.CSS_SELECTOR, "[data-test='subtotal-label']")
    TAX = (By.CSS_SELECTOR, "[data-test='tax-label']")
    TOTAL = (By.CSS_SELECTOR, "[data-test='total-label']")
    COMPLETE_HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")

    def fill_details(self, first, last, postal):
        self.type(self.FIRST_NAME, first)
        self.type(self.LAST_NAME, last)
        self.type(self.POSTAL_CODE, postal)
        self.click(self.CONTINUE)

    def submit_empty_form(self):
        self.click(self.CONTINUE)

    def error_message(self):
        return self.text_of(self.ERROR)

    @staticmethod
    def _amount(text):
        return float(text.split("$")[-1])

    def subtotal(self):
        return self._amount(self.text_of(self.SUBTOTAL))

    def tax(self):
        return self._amount(self.text_of(self.TAX))

    def total(self):
        return self._amount(self.text_of(self.TOTAL))

    def finish(self):
        self.click(self.FINISH)

    def confirmation_message(self):
        return self.text_of(self.COMPLETE_HEADER)
