import pytest
from playwright.sync_api import expect


def test_bmo_navigation(rpage):
    rpage.goto("https://www.bmo.com/en-us/main/personal/")
    # page.get_by_role("link", name="Go to B M O U S homepage.").click()
    rpage.get_by_role("menuitem", name="Checking & Savings").click()
    rpage.get_by_role("menuitem", name="Access the B M O Bank").click()
    expect(rpage.get_by_role("heading", name="Bank Accounts", exact=True).get_by_role("paragraph")).to_be_visible()
    rpage.get_by_role("menuitem", name="Credit Cards").click()
    rpage.get_by_role("menuitem", name="Credit Cards overview page").click()
    expect(rpage.get_by_role("heading", name="Get a credit card that")).to_be_visible()
    rpage.get_by_role("menuitem", name="Mortgages").click()
    rpage.get_by_role("menuitem", name="Mortgages Overview").click()
    expect(rpage.get_by_role("heading", name="Mortgages", exact=True).get_by_role("paragraph")).to_be_visible()
    expect(rpage.get_by_role("button", name="Toggle sign in menu navigation")).to_be_visible()
