from selenium.webdriver.common.by import By


class LoginPageLocators:
    USERNAME_INPUT = (By.CSS_SELECTOR, "input[data-test='username']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[data-test='password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "input[data-test='login-button']")
    ERROR_MESSAGE = (By.XPATH, "//h3[@data-test='error']")


class InventoryPageLocators:
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button[data-test^='add-to-cart']")
    REMOVE_FROM_CART_BUTTON = (By.CSS_SELECTOR, "button[data-test^='remove']")
    CART_LINK = (By.CSS_SELECTOR, "a[data-test='shopping-cart-link']")
    ITEM_NAME = (By.XPATH, "//div[@data-test='inventory-item-name']")
    ITEM_PRICE = (By.XPATH, "//div[@data-test='inventory-item-price']")
    SORT_DROPDOWN = (By.XPATH, "//select[@data-test='product-sort-container']")
    ADD_TO_CART_SPECIFIC = (By.XPATH, "//button[contains(@data-test, 'add-to-cart')]")


class CartPageLocators:
    CHECKOUT_BUTTON = (By.CSS_SELECTOR, "button[data-test='checkout']")
    CONTINUE_SHOPPING_BUTTON = (By.CSS_SELECTOR, "button[data-test='continue-shopping']")
    CART_ITEM = (By.XPATH, "//div[@data-test='inventory-item']")
    REMOVE_FROM_CART_BUTTON = (By.XPATH, "//button[contains(@data-test, 'remove')]")


class CheckoutPageLocators:
    FIRST_NAME_INPUT = (By.CSS_SELECTOR, "input[data-test='firstName']")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[data-test='lastName']")
    POSTAL_CODE_INPUT = (By.CSS_SELECTOR, "input[data-test='postalCode']")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "input[data-test='continue']")
    FINISH_BUTTON = (By.CSS_SELECTOR, "button[data-test='finish']")
    CHECKOUT_COMPLETE_HEADER = (By.XPATH, "//h2[@data-test='complete-header']")
    ERROR_MESSAGE = (By.XPATH, "//h3[@data-test='error']")