
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage


def test_add_product_to_empty_cart(open_homepage):

    page = open_homepage

    # Create Page Object instances
    home = HomePage(page)
    product = ProductPage(page)
    cart = CartPage(page)

    # Step 1: Open the required product
    home.open_product("Samsung galaxy s6")

    # Step 2: Wait for and handle the browser alert
    with page.expect_event("dialog") as dialog_info:
        product.add_to_cart()

    dialog = dialog_info.value

    assert dialog.message == "Product added"

    dialog.accept()

    # Step 3: Open the cart
    cart.open_cart()

    # Step 4: Verify that the product appears in the cart
    expect(
        page.locator("#tbodyid tr")
    ).to_contain_text("Samsung galaxy s6")
