from selenium.webdriver.support.ui import Select
from src.ui.pages.base_page import BasePage
from src.ui.locators.saucedemo_locators import InventoryPageLocators


class InventoryPage(BasePage):
    def add_item_to_cart_by_index(self, index=0):
        add_buttons = self.find_elements(InventoryPageLocators.ADD_TO_CART_BUTTON)
        if index < len(add_buttons):
            add_buttons[index].click()

    def add_item_to_cart_by_name(self, name):
        items = self.find_elements(InventoryPageLocators.ITEM_NAME)
        for i, item in enumerate(items):
            if item.text == name:
                add_button_locator = (InventoryPageLocators.ADD_TO_CART_SPECIFIC[0],
                                      f"//button[contains(@data-test, 'add-to-cart') and preceding-sibling::div[@data-test='inventory-item-name' and text()='{name}']]")
                self.click(add_button_locator)
                return

    def remove_item_from_cart_by_index(self, index=0):
        remove_buttons = self.find_elements(InventoryPageLocators.REMOVE_FROM_CART_BUTTON)
        if index < len(remove_buttons):
            remove_buttons[index].click()

    def go_to_cart(self):
        self.click(InventoryPageLocators.CART_LINK)

    def get_item_names(self):
        elements = self.find_elements(InventoryPageLocators.ITEM_NAME)
        return [el.text for el in elements]

    def get_item_prices(self):
        elements = self.find_elements(InventoryPageLocators.ITEM_PRICE)
        return [float(el.text.replace('$', '')) for el in elements]

    def sort_by_price_low_to_high(self):
        dropdown = self.find_element(InventoryPageLocators.SORT_DROPDOWN)
        select = Select(dropdown)
        select.select_by_value("lohi")