from playwright.sync_api import Page


class CheckoutPage:
    """Page Object covering the cart and the 3 checkout steps."""

    def __init__(self, page: Page):
        self.page = page
        self.cart_items = page.locator('[data-test="inventory-item"]')
        self.checkout_button = page.locator('[data-test="checkout"]')
        self.first_name = page.locator('[data-test="firstName"]')
        self.last_name = page.locator('[data-test="lastName"]')
        self.postal_code = page.locator('[data-test="postalCode"]')
        self.continue_button = page.locator('[data-test="continue"]')
        self.finish_button = page.locator('[data-test="finish"]')
        self.subtotal = page.locator('[data-test="subtotal-label"]')
        self.complete_header = page.locator('[data-test="complete-header"]')
        self.error = page.locator('[data-test="error"]')

    def start_checkout(self):
        self.checkout_button.click()

    def fill_customer_info(self, first: str, last: str, postal: str):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postal)
        self.continue_button.click()

    def finish(self):
        self.finish_button.click()
