import re
from playwright.sync_api import expect

class CartPage:

    def __init__(self, page):
        self.page = page

    def open_cart(self):
        self.page.get_by_role(
            "link", name="Cart", exact=True
        ).click()

    def get_product_names(self):
        rows = self.page.locator("#tbodyid tr")
        return rows.locator("td:nth-child(2)").all_text_contents()

    # def get_total_price(self):
    #     total = self.page.locator("#totalp")
    #     return total.inner_text()
    def get_total_price(self):
        total = self.page.locator("#totalp")

    # Wait until the total contains a number
        expect(total).to_have_text(
        re.compile(r"\d+"),
        timeout=10000
        )

        return total.inner_text()

    def delete_product(self, product_name):
        row = self.page.locator("#tbodyid tr").filter(
            has_text=product_name
        )
        row.get_by_text("Delete", exact=True).click()
    # def get_product_prices(self):
    #     rows = self.page.locator("#tbodyid tr")
    #     return rows.locator("td:nth-child(3)").all_text_contents()
    def get_product_prices(self):

        rows = self.page.locator("#tbodyid tr")

    # Wait until at least one product row is visible
        expect(rows.first).to_be_visible(timeout=15000)

    # Retrieve prices from the third column
        prices = rows.locator("td:nth-child(3)").all_text_contents()

        return prices