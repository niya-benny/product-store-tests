
class HomePage:

    def __init__(self, page):
        self.page = page

    def open_product(self, product_name):
        self.page.get_by_text(
            product_name, exact=True
        ).click()

    def select_category(self, category_name):
        self.page.get_by_text(
            category_name, exact=True
        ).click()
    def go_to_homepage(self):
        self.page.goto("https://www.demoblaze.com/")