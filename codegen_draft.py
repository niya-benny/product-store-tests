import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.demoblaze.com/")
    page.get_by_role("link", name="Samsung galaxy s6").click()
    page.once("dialog", lambda dialog: dialog.dismiss())
    page.get_by_role("link", name="Add to cart").click()
    page.get_by_role("link", name="Cart", exact=True).click()
    page.get_by_role("button", name="Place Order").click()
    page.get_by_role("textbox", name="Total: 360 Name:").click()
    page.get_by_role("textbox", name="Total: 360 Name:").fill("Niya")
    page.get_by_role("textbox", name="Country:").dblclick()
    page.get_by_role("textbox", name="Country:").fill("India")
    page.get_by_role("textbox", name="City:").dblclick()
    page.get_by_role("textbox", name="City:").fill("Kochi")
    page.get_by_role("textbox", name="Credit card:").dblclick()
    page.get_by_role("textbox", name="Credit card:").fill("123456")
    page.get_by_role("textbox", name="Month:").dblclick()
    page.get_by_role("textbox", name="Month:").fill("Dec")
    page.get_by_role("textbox", name="Year:").click()
    page.get_by_role("textbox", name="Year:").fill("2026")
    page.get_by_role("button", name="Purchase").click()
    page.get_by_role("dialog", name="Place order").click()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
