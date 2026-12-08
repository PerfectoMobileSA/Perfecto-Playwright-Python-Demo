from reporting import step


def test_wikipedia_ios(ios_page):
    """Open Wikipedia on a Perfecto iOS device (WebKit)."""
    with step(ios_page, "Go to Wikipedia"):
        ios_page.goto("https://en.wikipedia.org/wiki/Main_Page")

    with step(ios_page, "Verify page title"):
        assert "Wikipedia" in ios_page.title(), f"Unexpected title: {ios_page.title()}"
