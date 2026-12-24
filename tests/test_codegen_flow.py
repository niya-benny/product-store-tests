
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_codegen_shopping_flow(open_homepage):

    page = open_homepage

    # Step 1: Open the product
    home = HomePage(page)
    home.open_product("Samsung galaxy s6")

    # Step 2: Add product to cart
    product = ProductPage(page)

    page.once("dialog", lambda dialog: dialog.accept())
    product.add_to_cart()

    # Step 3: Open cart
    cart = CartPage(page)
    cart.open_cart()

    # Step 4: Open checkout
    checkout = CheckoutPage(page)
    checkout.open_place_order()

    # Step 5: Fill checkout details
    checkout.fill_name("Niya")
    checkout.fill_checkout_details(
        country="India",
        city="Kochi",
        card="123456",
        month="Dec",
        year="2026"
    )

    # Step 6: Purchase
    checkout.click_purchase()

    # Step 7: Verify purchase confirmation
    assert checkout.is_purchase_confirmation_visible()
