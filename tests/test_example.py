
import json
import pytest
from playwright.sync_api import expect

import reporting

def test_wikipedia_navigation(rpage):
    """
    Test navigation through Wikipedia and verify key UI elements are visible.
    """
    reporter = reporting.CustomReporterConfig()
    test_context = type("TestContext", (), {"title": "test_wikipedia_navigation"})()
    reporter.on_test_begin(rpage, test_context)

    try:
        reporter.on_step_begin(rpage, test_context, None, type("Step", (), {"category": "test.step", "title": "Go to Wikipedia"})())
        rpage.goto("https://en.wikipedia.org/wiki/Main_Page")

        reporter.on_step_begin(rpage, test_context, None, type("Step", (), {"category": "test.step", "title": "Verify page title"})())

        assert "Wikipedia" in rpage.title(), "Page title does not contain 'Wikipedia'"
        reporter.on_step_begin(rpage, test_context, None, type("Step", (), {"category": "test.step", "title": "Search for Playwright testing"})())
        rpage.get_by_role("searchbox", name="Search Wikipedia").fill("Playwright testing")
        rpage.get_by_role("button", name="Search").click()
        reporter.on_step_begin(rpage, test_context, None, type("Step", (), {"category": "test.step", "title": "Verify search results heading"})())
        expect(rpage.get_by_role("heading", name="Search results")).to_be_visible()
        reporter.on_test_end(rpage,test_context,{"success": True})
    except Exception as exc:
        reporter.on_error(rpage,exc)
        reporter.on_test_end(rpage,test_context,{"success": False, "error": str(exc)})
        raise



