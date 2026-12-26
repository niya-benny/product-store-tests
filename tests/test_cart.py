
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


def test_verify_cart_total(open_homepage):

    page = open_homepage

    # Create Page Object instances
    home = HomePage(page)
    product = ProductPage(page)
    cart = CartPage(page)

    # Products to be added
    products = [
        "Samsung galaxy s6",
        "Nokia lumia 1520",
        "Nexus 6"
    ]

    # Add each product to the cart
    for product_name in products:

        # Open the product
        home.open_product(product_name)

        # Wait for the Add to Cart alert
        with page.expect_event("dialog") as dialog_info:
            product.add_to_cart()

        # Accept the alert
        dialog = dialog_info.value
        assert dialog.message == "Product added"
        dialog.accept()

        # Return to homepage for the next product
        home.go_to_homepage()

    # Open the cart
    cart.open_cart()

    expect(page.locator("#tbodyid tr")).to_have_count(3, timeout=15000)
    expect(page.locator("#totalp")).to_have_text("1830", timeout=15000)
    # Retrieve individual product prices
    prices = cart.get_product_prices()
    # print("Product prices:", prices)

    # Convert prices from strings to integers
    actual_prices = [int(price) for price in prices]

    # Calculate expected total
    expected_total = sum(actual_prices)
    # print("Expected total:", expected_total)

    # Retrieve the total displayed on the website
    displayed_total = int(cart.get_total_price())

    # Verify the cart total
    assert displayed_total == expected_total


def test_delete_product_from_cart(open_homepage):

    page = open_homepage

    # Create Page Object instances
    home = HomePage(page)
    product = ProductPage(page)
    cart = CartPage(page)

    # Products to be added
    products = [
        "Samsung galaxy s6",
        "Sony vaio i5"
    ]

    # Add both products to the cart
    for product_name in products:

        home.open_product(product_name)

        # Handle the Add to Cart alert
        with page.expect_event("dialog") as dialog_info:
            product.add_to_cart()

        dialog = dialog_info.value
        assert dialog.message == "Product added"
        dialog.accept()

        # Return to homepage
        home.go_to_homepage()

    # Open the cart
    cart.open_cart()

    # Wait until both products appear
    rows = page.locator("#tbodyid tr")
    expect(rows).to_have_count(2, timeout=15000)

    # Verify both products are displayed
    product_names = cart.get_product_names()

    assert "Samsung galaxy s6" in product_names
    assert "Sony vaio i5" in product_names

    # Verify initial total
    initial_total = int(cart.get_total_price())

    assert initial_total == 1150

    # Delete Samsung galaxy s6
    cart.delete_product("Samsung galaxy s6")

    # Wait until only one product remains
    expect(rows).to_have_count(1, timeout=15000)

    # Verify Samsung galaxy s6 is removed
    updated_names = cart.get_product_names()

    assert "Samsung galaxy s6" not in updated_names
    assert "Sony vaio i5" in updated_names

    # Verify updated total
    updated_total = int(cart.get_total_price())

    assert updated_total == 790
