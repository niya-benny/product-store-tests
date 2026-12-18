
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_missing_name_field(open_homepage):

    page = open_homepage

    home = HomePage(page)
    product = ProductPage(page)
    cart = CartPage(page)
    checkout = CheckoutPage(page)

    # Step 1: Open a product
    home.open_product("Samsung galaxy s6")

    # Step 2: Add the product to cart
    with page.expect_event("dialog") as dialog_info:
        product.add_to_cart()

    dialog = dialog_info.value
    assert dialog.message == "Product added"
    dialog.accept()

    # Step 3: Go to cart
    cart.open_cart()

    # Step 4: Open Place Order form
    checkout.open_place_order()

    # Step 5: Fill all fields except Name
    checkout.fill_checkout_details(
        country="India",
        city="Kochi",
        card="123456",
        month="12",
        year="2026"
    )

    # Step 6: Capture and handle the alert
    dialog_messages = []

    def handle_dialog(dialog):
        dialog_messages.append(dialog.message)
        dialog.accept()

    page.once("dialog", handle_dialog)

    checkout.click_purchase()

    # Step 7: Verify validation message
    assert dialog_messages == [
        "Please fill out Name and Creditcard."
    ]
