class ProductPage:

    def __init__(self, page):
        self.page = page

    def open_product(self, product_name):
        self.page.get_by_text(product_name).click()

    def add_to_cart(self):
        self.page.get_by_role(
            "link", name="Add to cart"
        ).click()
    def get_product_name(self):
        return self.page.locator("h2.name").inner_text()

    def get_product_price(self):
        price_text = self.page.locator(
        "h3.price-container"
    ).inner_text()

        return int(price_text.replace("$", "").split()[0])