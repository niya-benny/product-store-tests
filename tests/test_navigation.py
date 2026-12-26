import pytest
import platform
from playwright.sync_api import expect
from pages.home_page import HomePage
from pages.product_page import ProductPage

@pytest.mark.xfail(
    reason="BUG-01: Browser Back does not return to homepage in one click",
    strict=True
)

def test_browser_back_after_adding_product(open_homepage):

    page = open_homepage

    home = HomePage(page)
    product = ProductPage(page)

    # Step 1: Record browser and operating system details
    browser = page.context.browser

    print("Browser:", browser.browser_type.name)
    print("Browser Version:", browser.version)
    print("Operating System:", platform.platform())

    # Step 2: Record the homepage URL
    homepage_url = page.url

    # Step 3: Open a product
    home.open_product("Samsung galaxy s6")

    product_url = page.url
    assert product_url != homepage_url

    # Step 4: Add the product to the cart
    with page.expect_event("dialog") as dialog_info:
        product.add_to_cart()

    dialog = dialog_info.value
    assert dialog.message == "Product added"
    dialog.accept()

    # Step 5: Click browser Back once
    page.go_back()

    # Step 6: Verify that the browser returned to the homepage
    expect(page).to_have_url(homepage_url, timeout=10000)
