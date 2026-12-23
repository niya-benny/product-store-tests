
from playwright.sync_api import expect


class CheckoutPage:

    def __init__(self, page):
        self.page = page

    
    # def open_place_order(self):
    #     self.page.get_by_role(
    #     "button", name="Place Order"
    #     ).click()

    #     modal = self.page.locator("#orderModal")

    #     expect(modal).to_be_visible()

    # # Wait for modal animations to finish
    #     modal.evaluate("""
    #     element => Promise.all(
    #         element.getAnimations({subtree: true})
    #             .map(animation => animation.finished)
    #     )
    #     """)

    # 
    
    def open_place_order(self):
        self.page.get_by_role(
        "button", name="Place Order"
    ).click()

        modal = self.page.locator("#orderModal")

        expect(modal).to_be_visible(timeout=10000)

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
    def fill_name(self, name):
        self.page.locator("#name").fill(name)
    
    def is_purchase_confirmation_visible(self):
        confirmation = self.page.get_by_text(
        "Thank you for your purchase!",
        exact=True
    )

        try:
            confirmation.wait_for(
            state="visible",
            timeout=5000
        )
            return True
        except:
            return False

    def get_purchase_confirmation_details(self):

        confirmation = self.page.locator(".sweet-alert")

        expect(confirmation).to_be_visible(timeout=10000)

        return confirmation.inner_text()


    def close_purchase_confirmation(self):

        self.page.get_by_role(
        "button", name="OK", exact=True
    ).click()
