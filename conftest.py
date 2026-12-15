import pytest

from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

BASE_API_URL = "https://jsonplaceholder.typicode.com"
STANDARD_USER = "standard_user"
PASSWORD = "secret_sauce"  # public demo password published by saucedemo.com


@pytest.fixture
def login_page(page):
    """Opens the login page."""
    lp = LoginPage(page)
    lp.open()
    return lp


@pytest.fixture
def inventory_page(page, login_page):
    """Logs in as a standard user and returns the products page."""
    login_page.login(STANDARD_USER, PASSWORD)
    return InventoryPage(page)


@pytest.fixture
def checkout_page(page):
    return CheckoutPage(page)


@pytest.fixture(scope="session")
def api(playwright):
    """HTTP client for API tests (no browser needed)."""
    ctx = playwright.request.new_context(
        base_url=BASE_API_URL,
        extra_http_headers={"Accept": "application/json"},
    )
    yield ctx
    ctx.dispose()
