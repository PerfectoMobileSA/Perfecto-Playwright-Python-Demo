
import pytest
from playwright.sync_api import expect

def test_wikipedia_navigation(rpage):
    """
    Test navigation through Wikipedia and verify key UI elements are visible.
    """
    rpage.goto("https://en.wikipedia.org/wiki/Main_Page")
    assert "Wikipedia" in rpage.title(), "Page title does not contain 'Wikipedia'"

    rpage.get_by_role("searchbox", name="Search Wikipedia").fill("Playwright testing")
    rpage.get_by_role("button", name="Search").click()
    expect(rpage.get_by_role("heading", name="Search results")).to_be_visible()



