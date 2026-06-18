from src.ui.pages.base_page import BasePage
from src.ui.locators.saucedemo_locators import CartPageLocators


class CartPage(BasePage):
    def proceed_to_checkout(self):
        self.click(CartPageLocators.CHECKOUT_BUTTON)

    def continue_shopping(self):
        self.click(CartPageLocators.CONTINUE_SHOPPING_BUTTON)

    def get_cart_items_count(self):
        items = self.find_elements(CartPageLocators.CART_ITEM)
        return len(items)

    def remove_item_from_cart(self, index=0):
        remove_buttons = self.find_elements(CartPageLocators.REMOVE_FROM_CART_BUTTON)
        if index < len(remove_buttons):
            remove_buttons[index].click()