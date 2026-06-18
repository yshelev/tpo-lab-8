from src.ui.pages.base_page import BasePage
from src.ui.locators.saucedemo_locators import CheckoutPageLocators


class CheckoutPage(BasePage):
    def fill_checkout_form(self, first_name, last_name, postal_code):
        self.send_keys(CheckoutPageLocators.FIRST_NAME_INPUT, first_name)
        self.send_keys(CheckoutPageLocators.LAST_NAME_INPUT, last_name)
        self.send_keys(CheckoutPageLocators.POSTAL_CODE_INPUT, postal_code)

    def continue_checkout(self):
        self.click(CheckoutPageLocators.CONTINUE_BUTTON)

    def finish_checkout(self):
        self.click(CheckoutPageLocators.FINISH_BUTTON)

    def get_complete_header(self):
        return self.get_text(CheckoutPageLocators.CHECKOUT_COMPLETE_HEADER)

    def get_error_message(self):
        return self.get_text(CheckoutPageLocators.ERROR_MESSAGE)