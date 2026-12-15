import pytest
from playwright.sync_api import expect

from conftest import PASSWORD, STANDARD_USER
from pages.inventory_page import InventoryPage


@pytest.mark.smoke
def test_login_with_valid_user(page, login_page):
    login_page.login(STANDARD_USER, PASSWORD)
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(InventoryPage(page).title).to_have_text("Products")


def test_login_locked_out_user(login_page):
    login_page.login("locked_out_user", PASSWORD)
    expect(login_page.error).to_contain_text("locked out")


def test_login_wrong_password(login_page):
    login_page.login(STANDARD_USER, "wrong_password")
    expect(login_page.error).to_contain_text(
        "Username and password do not match any user"
    )


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("", PASSWORD, "Username is required"),
        (STANDARD_USER, "", "Password is required"),
    ],
)
def test_login_missing_fields(login_page, username, password, expected_error):
    login_page.login(username, password)
    expect(login_page.error).to_contain_text(expected_error)


def test_logout_returns_to_login(page, inventory_page, login_page):
    inventory_page.logout()
    expect(page).to_have_url("https://www.saucedemo.com/")
    expect(login_page.login_button).to_be_visible()
