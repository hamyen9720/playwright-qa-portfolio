import pytest
from playwright.sync_api import expect

BACKPACK = "sauce-labs-backpack"
BIKE_LIGHT = "sauce-labs-bike-light"


@pytest.mark.smoke
def test_add_item_updates_cart_badge(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    expect(inventory_page.cart_badge).to_have_text("1")


def test_remove_item_updates_cart_badge(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    expect(inventory_page.cart_badge).to_have_text("2")
    inventory_page.remove_from_cart(BACKPACK)
    expect(inventory_page.cart_badge).to_have_text("1")


def test_sort_by_price_low_to_high(inventory_page):
    inventory_page.sort_by("lohi")
    prices = inventory_page.price_values()
    assert len(prices) > 1
    assert prices == sorted(prices)


def test_cart_contains_added_item(inventory_page, checkout_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.open_cart()
    expect(checkout_page.cart_items).to_have_count(1)
    expect(checkout_page.cart_items).to_contain_text("Sauce Labs Backpack")


@pytest.mark.smoke
def test_complete_checkout_happy_path(inventory_page, checkout_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.open_cart()
    checkout_page.start_checkout()
    checkout_page.fill_customer_info("Linh", "Nguyen", "100000")
    expect(checkout_page.subtotal).to_contain_text("$29.99")
    checkout_page.finish()
    expect(checkout_page.complete_header).to_have_text("Thank you for your order!")


def test_checkout_requires_first_name(inventory_page, checkout_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.open_cart()
    checkout_page.start_checkout()
    checkout_page.fill_customer_info("", "Nguyen", "100000")
    expect(checkout_page.error).to_contain_text("First Name is required")
