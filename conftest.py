
import pytest
from pages.home_page import HomePage
from pages.product_page import ProductPage
from playwright.sync_api import expect

BASE_URL = "https://www.demoblaze.com/"


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture
def open_homepage(page, base_url):
    page.goto(base_url)
    return page

@pytest.fixture
def add_product_to_cart(open_homepage):
    page = open_homepage

    def _add_product(product_name):
        home = HomePage(page)
        product = ProductPage(page)

        # Open the selected product
        home.open_product(product_name)

        # Add product to cart
        with page.expect_event("dialog") as dialog_info:
            product.add_to_cart()

        dialog = dialog_info.value
        dialog.accept()

        # Return to homepage
        page.goto("https://www.demoblaze.com/")

        # Wait until homepage products are available
        expect(
            page.get_by_text(product_name, exact=True)
        ).to_be_visible(timeout=15000)

    return _add_product