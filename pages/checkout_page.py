
from playwright.sync_api import expect


class CheckoutPage:

    def __init__(self, page):
        self.page = page

    
    def open_place_order(self):
        self.page.get_by_role(
        "button", name="Place Order"
        ).click()

        modal = self.page.locator("#orderModal")

        expect(modal).to_be_visible()

    # Wait for modal animations to finish
        modal.evaluate("""
        element => Promise.all(
            element.getAnimations({subtree: true})
                .map(animation => animation.finished)
        )
        """)


    def fill_checkout_details(self, country, city, card, month, year):

        self.page.locator("#country").fill(country)
        self.page.locator("#city").fill(city)
        self.page.locator("#card").fill(card)
        self.page.locator("#month").fill(month)
        self.page.locator("#year").fill(year)

    def click_purchase(self):
        self.page.get_by_role(
            "button", name="Purchase", exact=True
        ).click()
