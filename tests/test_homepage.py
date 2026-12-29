
import re
from playwright.sync_api import expect
from pages.home_page import HomePage


def test_homepage_slideshow_navigation(open_homepage):

    page = open_homepage
    home = HomePage(page)

    # Step 1: Identify the total number of slides
    slide_count = home.get_slide_count()

    assert slide_count > 1, "Homepage should contain multiple slides"

    # Step 2: Verify that the first slide is displayed
    assert home.get_active_slide_index() == 0

    slides = page.locator(".carousel-item")

    # Verify that every slide image loads successfully
    for index in range(slide_count):

        image = slides.nth(index).locator("img")

        expect(image).to_be_visible(timeout=10000)

        image_loaded = image.evaluate(
        "(img) => img.complete && img.naturalWidth > 0"
    )

        assert image_loaded, f"Image in slide {index + 1} failed to load"

    # Step 3: Click Next until the last slide is reached
    for index in range(1, slide_count):

        home.click_next_slide()

        expect(slides.nth(index)).to_have_class(
            re.compile(r"\bactive\b")
        )

    # Step 4: Verify that the last slide is displayed
    assert home.get_active_slide_index() == slide_count - 1

    # Step 5: Click Previous
    home.click_previous_slide()

    # Step 6: Verify that the previous slide is displayed
    expect(slides.nth(slide_count - 2)).to_have_class(
        re.compile(r"\bactive\b")
    )
