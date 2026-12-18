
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
    
    def get_slide_count(self):
        return self.page.locator(".carousel-item").count()

    def get_active_slide_index(self):
        slides = self.page.locator(".carousel-item")

        for index in range(slides.count()):
            slide_class = slides.nth(index).get_attribute("class") or ""

            if "active" in slide_class.split():
                return index

        return -1

    def click_next_slide(self):
        self.page.locator(".carousel-control-next").click()

    def click_previous_slide(self):
        self.page.locator(".carousel-control-prev").click()
