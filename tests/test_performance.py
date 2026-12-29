
import csv
import time
from pathlib import Path
import pytest
from playwright.sync_api import expect
from pages.home_page import HomePage

@pytest.mark.performance
def test_measure_product_page_load_time(open_homepage, base_url):

    page = open_homepage
    home = HomePage(page)

    product_name = "Samsung galaxy s6"
    load_times = []

    # Measure product-page loading time 20 times
    for iteration in range(20):

        # Navigate to homepage
        page.goto(base_url)

        # Wait until the product is available
        product_link = page.get_by_text(
            product_name, exact=True
        )
        expect(product_link).to_be_visible(timeout=15000)

        # Start measuring
        start_time = time.perf_counter()

        # Open the product page
        home.open_product(product_name)

        # Wait until product details are displayed
        product_heading = page.locator("h2.name")
        expect(product_heading).to_have_text(
            product_name, timeout=15000
        )

        # Stop measuring
        end_time = time.perf_counter()

        load_time = (end_time - start_time) * 1000
        load_times.append(load_time)

        print(
            f"Iteration {iteration + 1}: "
            f"{load_time:.2f} ms"
        )

    # Save measurements to CSV
    output_path = (
        Path(__file__).resolve().parents[1]
        / "data"
        / "performance_results.csv"
    )

    with open(output_path, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)

        writer.writerow(["Iteration", "Load_Time_ms"])

        for index, load_time in enumerate(load_times, start=1):
            writer.writerow([index, round(load_time, 2)])

    print(f"\nResults saved to: {output_path}")

    assert len(load_times) == 20
