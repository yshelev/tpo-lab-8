import pytest
from base_test import BaseTest


class TestSauceDemo(BaseTest):

    @pytest.mark.UI
    def test_login_standard_user(self, login_page, inventory_page):
        login_page.login("standard_user", "secret_sauce")
        assert inventory_page.get_url() == "https://www.saucedemo.com/inventory.html"

    @pytest.mark.UI
    def test_login_locked_out_user(self, login_page):
        login_page.login("locked_out_user", "secret_sauce")
        assert login_page.is_error_message_displayed()
        assert "Epic sadface: Sorry, this user has been locked out." in login_page.get_error_message()

    @pytest.mark.UI
    def test_login_without_credentials(self, login_page):
        login_page.login("", "")
        assert login_page.is_error_message_displayed()
        assert "Epic sadface: Username is required" in login_page.get_error_message()

    @pytest.mark.UI
    def test_add_item_to_cart(self, login_page, inventory_page, cart_page):
        login_page.login("standard_user", "secret_sauce")
        inventory_page.add_item_to_cart_by_index(0)
        inventory_page.go_to_cart()
        assert cart_page.get_cart_items_count() == 1

    @pytest.mark.UI
    def test_add_multiple_items_to_cart(self, login_page, inventory_page, cart_page):
        login_page.login("standard_user", "secret_sauce")
        inventory_page.add_item_to_cart_by_index(0)
        inventory_page.add_item_to_cart_by_index(1)
        inventory_page.go_to_cart()
        assert cart_page.get_cart_items_count() == 2

    @pytest.mark.UI
    def test_remove_item_from_cart(self, login_page, inventory_page, cart_page):
        login_page.login("standard_user", "secret_sauce")
        inventory_page.add_item_to_cart_by_index(0)
        inventory_page.go_to_cart()
        cart_page.remove_item_from_cart(0)
        assert cart_page.get_cart_items_count() == 0

    @pytest.mark.UI
    def test_checkout_complete(self, login_page, inventory_page, cart_page, checkout_page):
        login_page.login("standard_user", "secret_sauce")
        inventory_page.add_item_to_cart_by_index(0)
        inventory_page.go_to_cart()
        cart_page.proceed_to_checkout()
        checkout_page.fill_checkout_form("John", "Doe", "12345")
        checkout_page.continue_checkout()
        checkout_page.finish_checkout()
        assert checkout_page.get_complete_header() == "Thank you for your order!"

    @pytest.mark.UI
    def test_checkout_empty_cart(self, login_page, inventory_page, cart_page):
        login_page.login("standard_user", "secret_sauce")
        inventory_page.go_to_cart()
        cart_page.proceed_to_checkout()
        assert cart_page.get_url() == "https://www.saucedemo.com/cart.html"

    @pytest.mark.UI
    def test_product_sorting(self, login_page, inventory_page):
        login_page.login("standard_user", "secret_sauce")
        inventory_page.sort_by_price_low_to_high()
        prices = inventory_page.get_item_prices()
        assert prices == sorted(prices)

    @pytest.mark.UI
    def test_logout(self, login_page, inventory_page):
        login_page.login("standard_user", "secret_sauce")
        login_page.driver.get("https://www.saucedemo.com/")
        assert login_page.get_url() == "https://www.saucedemo.com/"