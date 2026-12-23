
from datetime import datetime
from playwright.sync_api import expect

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
    # dialog_messages = []

    # def handle_dialog(dialog):
    #     dialog_messages.append(dialog.message)
    #     dialog.accept()

    # # page.once("dialog", handle_dialog)

    # # checkout.click_purchase()

    # with page.expect_event("dialog", timeout=10000) as dialog_info:
    #     checkout.click_purchase()

    # dialog = dialog_info.value

    # print("Alert Message:", dialog.message)

    # assert dialog.message == "Please fill out Name and Creditcard."

    # dialog.accept()

    # # Step 7: Verify validation message
    # assert dialog_messages == [
    #     "Please fill out Name and Creditcard."
    # ]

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

def test_missing_credit_card_field(open_homepage):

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

    # Step 4: Open Place Order form
    checkout.open_place_order()

    # Step 5: Fill all fields except Credit Card
    checkout.fill_name("Niya Benny")

    checkout.fill_checkout_details(
        country="India",
        city="Kochi",
        card="",
        month="12",
        year="2026"
    )

    # Step 6: Capture and handle the alert
    # Verify the form values before purchase
    print("Name field:", page.locator("#name").input_value())
    print("Credit Card field:", page.locator("#card").input_value())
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



def test_missing_country_field(open_homepage):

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

    # Step 4: Open Place Order form
    checkout.open_place_order()

    # Step 5: Fill all fields except Country
    checkout.fill_name("Niya Benny")

    checkout.fill_checkout_details(
        country="",
        city="Kochi",
        card="123456",
        month="12",
        year="2026"
    )

    # # Step 6: Click Purchase
    # checkout.click_purchase()

    # # Step 7: Verify that purchase confirmation is NOT displayed
    # assert not checkout.is_purchase_confirmation_visible(), (
    #     "BUG-02: Purchase succeeded even though Country was blank."
    # )
    # Step 6: Click Purchase
    checkout.click_purchase()

# Step 7: Verify purchase confirmation is NOT displayed
    assert not checkout.is_purchase_confirmation_visible(), (
    "BUG-02: Purchase succeeded even though Country was blank."
)


def test_missing_city_field(open_homepage):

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

    # Step 4: Open Place Order form
    checkout.open_place_order()

    # Step 5: Fill all fields except City
    checkout.fill_name("Niya Benny")

    checkout.fill_checkout_details(
        country="India",
        city="",
        card="123456",
        month="12",
        year="2026"
    )

    # Step 6: Click Purchase
    checkout.click_purchase()

    # Step 7: Verify purchase confirmation is NOT displayed
    assert not checkout.is_purchase_confirmation_visible(), (
        "BUG-03: Purchase succeeded even though City was blank."
    )

def test_missing_month_field(open_homepage):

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

    # Step 4: Open Place Order form
    checkout.open_place_order()

    # Step 5: Fill all fields except Month
    checkout.fill_name("Niya Benny")

    checkout.fill_checkout_details(
        country="India",
        city="Kochi",
        card="123456",
        month="",
        year="2026"
    )

    # Step 6: Click Purchase
    checkout.click_purchase()

    # Step 7: Verify purchase confirmation is NOT displayed
    assert not checkout.is_purchase_confirmation_visible(), (
        "BUG-04: Purchase succeeded even though Month was blank."
    )


def test_missing_year_field(open_homepage):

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

    # Step 4: Open Place Order form
    checkout.open_place_order()

    # Step 5: Fill all fields except Year
    checkout.fill_name("Niya Benny")

    checkout.fill_checkout_details(
        country="India",
        city="Kochi",
        card="123456",
        month="12",
        year=""
    )

    # Step 6: Click Purchase
    checkout.click_purchase()

    # Step 7: Verify purchase confirmation is NOT displayed
    assert not checkout.is_purchase_confirmation_visible(), (
        "BUG-05: Purchase succeeded even though Year was blank."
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
    expected_date = datetime.now().strftime("%d/%m/%Y")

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