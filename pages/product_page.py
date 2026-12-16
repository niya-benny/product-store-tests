class ProductPage:

    def __init__(self, page):
        self.page = page

    def open_product(self, product_name):
        self.page.get_by_text(product_name).click()

    def add_to_cart(self):
        self.page.get_by_role(
            "link", name="Add to cart"
        ).click()
