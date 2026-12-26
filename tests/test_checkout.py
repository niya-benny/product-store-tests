import pytest
from datetime import datetime
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage



def known_bug(bug_id):
    return pytest.mark.xfail(
        reason=f"{bug_id}: blank field accepted",
        strict=True
    )


@pytest.mark.parametrize("blank", [
    "name",
    "card",
    pytest.param("country", marks=known_bug("BUG-02")),
    pytest.param("city", marks=known_bug("BUG-03")),
    pytest.param("month", marks=known_bug("BUG-04")),
    pytest.param("year", marks=known_bug("BUG-05")),
])
def test_blank_order_field_shows_alert(open_homepage, blank):

    page = open_homepage

    home = HomePage(page)
    product = ProductPage(page)
    cart = CartPage(page)
    checkout = CheckoutPage(page)

    # Step 1: Open a product
    home.open_product("Samsung galaxy s6")

    # Step 2: Add product to cart
    with page.expect_event("dialog") as dialog_info:
        product.add_to_cart()

    dialog = dialog_info.value
    assert dialog.message == "Product added"
    dialog.accept()

    # Step 3: Open cart
    cart.open_cart()
    # Verify that the product was added successfully
    expect(page.locator("#tbodyid tr")).to_have_count(1, timeout=15000)

    # Step 4: Open Place Order form
    checkout.open_place_order()

    # Step 5: Fill all fields except the selected blank field
    if blank != "name":
        checkout.fill_name("Niya Benny")

    details = {
        "country": "India",
        "city": "Kochi",
        "card": "123456",
        "month": "12",
        "year": "2026"
    }

    if blank != "name":
        details[blank] = ""

    checkout.fill_checkout_details(**details)

    # Step 6: Capture and accept the validation alert
    dialog_messages = []

    def handle_dialog(dialog):
        dialog_messages.append(dialog.message)
        dialog.accept()

    page.once("dialog", handle_dialog)

    checkout.click_purchase()

    # Step 7: Verify that a validation alert appeared
    assert dialog_messages, (
        f"No validation alert appeared when {blank} was blank."
    )

@pytest.mark.xfail(
    reason="BUG-06: Purchase confirmation date is incorrect",
    strict=True
)
def test_purchase_confirmation_details(open_homepage):

    page = open_homepage

    home = HomePage(page)
    product = ProductPage(page)
    cart = CartPage(page)
    checkout = CheckoutPage(page)

    # Step 1: Open a product
    home.open_product("Samsung galaxy s6")

    # Step 2: Add product to cart
    with page.expect_event("dialog") as dialog_info:
        product.add_to_cart()

    dialog = dialog_info.value
    assert dialog.message == "Product added"
    dialog.accept()

    # Step 3: Go to cart
    cart.open_cart()

    cart_total = int(cart.get_total_price())
    print("Cart Total Before Purchase:", cart_total)

    # Step 4: Open Place Order form
    checkout.open_place_order()

    # Step 5: Fill all checkout details
    checkout.fill_name("Niya Benny")

    checkout.fill_checkout_details(
        country="India",
        city="Kochi",
        card="123456",
        month="12",
        year="2026"
    )

    # Step 6: Click Purchase
    checkout.click_purchase()

    # Step 7: Retrieve confirmation details
    confirmation = checkout.get_purchase_confirmation_details()

    print("\nPurchase Confirmation Details:")
    print(confirmation)

        # Verify purchase confirmation details
    assert "Thank you for your purchase!" in confirmation
    assert "Niya Benny" in confirmation
    assert "123456" in confirmation
    assert f"Amount: {cart_total} USD" in confirmation

# Verify purchase date
    today = datetime.now()
    expected_date = f"{today.day}/{today.month}/{today.year}"

    assert f"Date: {expected_date}" in confirmation, (
    f"BUG-06: Incorrect purchase date. "
    f"Expected: {expected_date}"
)

    # Step 8: Verify confirmation details
    assert "Thank you for your purchase!" in confirmation
    assert "Niya Benny" in confirmation
    assert "123456" in confirmation

    # Step 9: Close confirmation
    checkout.close_purchase_confirmation()

@pytest.mark.xfail(
    reason="BUG-07: Purchase succeeds with an empty cart",
    strict=True
)
def test_place_order_with_empty_cart(open_homepage):

    page = open_homepage

    cart = CartPage(page)
    checkout = CheckoutPage(page)

    # Open the cart
    cart.open_cart()

    # Verify that the cart is empty
    expect(page.locator("#tbodyid tr")).to_have_count(0)

    # Open Place Order form
    checkout.open_place_order()

    # Fill all purchase details
    checkout.fill_name("Niya Benny")

    checkout.fill_checkout_details(
        country="India",
        city="Kochi",
        card="123456",
        month="12",
        year="2026"
    )

    # Click Purchase
    checkout.click_purchase()

    # Check whether purchase confirmation appears
    assert not checkout.is_purchase_confirmation_visible(), (
        "BUG-07: Application accepted the purchase "
        "even though the cart was empty."
    )