
import pytest

BASE_URL = "https://www.demoblaze.com/"


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture
def open_homepage(page, base_url):
    page.goto(base_url)
    return page
