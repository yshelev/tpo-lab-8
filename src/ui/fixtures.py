import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from src.ui.pages.base_page import BasePage
from src.ui.pages.login_page import LoginPage
from src.ui.pages.inventory_page import InventoryPage
from src.ui.pages.cart_page import CartPage
from src.ui.pages.checkout_page import CheckoutPage


@pytest.fixture(scope='function')
def driver():
    """Фикстура для создания и закрытия драйвера."""
    service = Service(ChromeDriverManager().install())
    browser = webdriver.Chrome(service=service)
    browser.maximize_window()
    browser.get("https://www.saucedemo.com/")
    yield browser
    browser.quit()


@pytest.fixture
def base_page(driver):
    return BasePage(driver=driver)


@pytest.fixture
def login_page(driver):
    return LoginPage(driver=driver)


@pytest.fixture
def inventory_page(driver):
    return InventoryPage(driver=driver)


@pytest.fixture
def cart_page(driver):
    return CartPage(driver=driver)


@pytest.fixture
def checkout_page(driver):
    return CheckoutPage(driver=driver)