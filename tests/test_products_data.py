
import csv
import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.product_page import ProductPage


# Read product details from CSV
def get_products():

    with open("data/products.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


# Calculate category count from CSV
def get_category_count(category):

    products = get_products()

    return sum(
        1 for product in products
        if product["category"] == category
    )


# Parametrize test using CSV data
@pytest.mark.parametrize("product", get_products())
def test_verify_product_details(open_homepage, product):

    page = open_homepage

    home = HomePage(page)
    product_page = ProductPage(page)

    # Select the product category
    home.select_category(product["category"])

    # Open the product
    home.open_product(product["name"])

    # Get product details from webpage
    actual_name = product_page.get_product_name()
    actual_price = product_page.get_product_price()

    # Convert expected CSV price into integer
    expected_price = int(product["price"])

    print("Product:", actual_name)
    print("Price:", actual_price)

    # Verify product name and price
    assert actual_name == product["name"]
    assert actual_price == expected_price


# Test category filtering
@pytest.mark.parametrize(
    "category",
    ["Phones", "Laptops", "Monitors"]
)
def test_category_filter(open_homepage, category):

    page = open_homepage
    home = HomePage(page)

    # Get expected count from CSV
    expected_count = get_category_count(category)

    # Select category
    home.select_category(category)

    # Locate product cards
    product_cards = page.locator("#tbodyid .col-lg-4")

    # Wait until products are visible
    # Wait for the category-specific product count
    expect(product_cards).to_have_count(
    expected_count,
    timeout=15000
)

    # Count displayed products
    actual_count = product_cards.count()

    print(f"Category: {category}")
    print(f"Expected count: {expected_count}")
    print(f"Actual count: {actual_count}")

    assert actual_count == expected_count
