
import json
import pytest
from playwright.sync_api import expect
from reporting import step


def test_wikipedia_navigation(rpage):
    """
    Test navigation through Wikipedia and verify key UI elements are visible.
    on_test_begin and on_test_end are called automatically!
    """
    with step(rpage, "Go to Wikipedia"):
        rpage.goto("https://en.wikipedia.org/wiki/Main_Page")

    with step(rpage, "Verify page title"):
        assert "Wikipedia" in rpage.title(), "Page title does not contain 'Wikipedia'"
    
    with step(rpage, "Search for Playwright testing"):
        rpage.get_by_role("searchbox", name="Search Wikipedia").fill("Playwright testing")
        rpage.get_by_role("button", name="Search").click()
    
    with step(rpage, "Verify search results heading"):
        expect(rpage.get_by_role("heading", name="Search results")).to_be_visible()



