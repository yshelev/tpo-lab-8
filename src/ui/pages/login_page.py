from src.ui.pages.base_page import BasePage
from src.ui.locators.saucedemo_locators import LoginPageLocators


class LoginPage(BasePage):
    def login(self, username, password):
        self.send_keys(LoginPageLocators.USERNAME_INPUT, username)
        self.send_keys(LoginPageLocators.PASSWORD_INPUT, password)
        self.click(LoginPageLocators.LOGIN_BUTTON)

    def get_error_message(self):
        return self.get_text(LoginPageLocators.ERROR_MESSAGE)

    def is_error_message_displayed(self):
        try:
            self.find_element(LoginPageLocators.ERROR_MESSAGE)
            return True
        except:
            return False