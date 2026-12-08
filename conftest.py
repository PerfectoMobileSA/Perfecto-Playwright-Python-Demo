import pytest
import os
import urllib.parse
import json
from dataclasses import dataclass
from playwright.sync_api import sync_playwright
from reporting import CustomReporterConfig


@dataclass
class TestContext:
    title: str
    success: bool = True
    failure_reason: str = ""


def _desktop_caps():
    return {
        "browserName": os.environ.get("BROWSER_NAME", "Chrome"),
        "browserVersion": os.environ.get("BROWSER_VERSION", "latest"),
        "platformName": os.environ.get("PLATFORM_NAME", "Windows"),
        "platformVersion": os.environ.get("PLATFORM_VERSION", "11"),
        "securityToken": os.environ.get("sec_token", ""),
        "report.jobName": os.environ.get("JOB_NAME", "job"),
        "report.jobNumber": int(os.environ.get("JOB_NUMBER", "1")),
        "report.jobBranch": os.environ.get("JOB_BRANCH", "1.1"),
    }


def _ios_caps():
    return {
        "platformName": "iOS",
        "deviceName": os.environ.get("DEVICE_NAME", ""),
        "securityToken": os.environ.get("sec_token", ""),
        "report.jobName": os.environ.get("JOB_NAME", "playwright-python-ios"),
        "report.jobNumber": int(os.environ.get("JOB_NUMBER", "1")),
        "report.jobBranch": os.environ.get("JOB_BRANCH", "1.1"),
    }


@pytest.fixture
def rpage(request):
    """Playwright page connected to Perfecto cloud with automatic test reporting."""
    yield from _perfecto_page(request, _desktop_caps(), "chromium")


@pytest.fixture
def ios_page(request):
    """Playwright WebKit page on a Perfecto iOS device with automatic reporting."""
    if not os.environ.get("DEVICE_NAME"):
        pytest.fail("Missing 'DEVICE_NAME' environment variable")
    yield from _perfecto_page(request, _ios_caps(), "webkit", has_touch=True)


def _perfecto_page(request, capabilities, engine, **context_opts):
    cloud = os.environ.get('cloud')
    if not cloud or not capabilities["securityToken"]:
        pytest.fail("Missing 'cloud' or 'sec_token' environment variables")
    
    wss = f"wss://{cloud}.perfectomobile.com/websocket?{urllib.parse.quote(json.dumps(capabilities, separators=(',', ':')))}"
    
    reporter = CustomReporterConfig()
    test_context = TestContext(title=request.node.name)
    
    try:
        with sync_playwright() as p:
            browser = None
            page = None
            try:
                browser = getattr(p, engine).connect(wss, timeout=90_000)
                if context_opts:
                    page = browser.new_context(**context_opts).new_page()
                else:
                    page = browser.new_page()
                page.set_default_timeout(100000)
                page.reporter = reporter
                page.test_context = test_context
                
                reporter.on_test_begin(page, test_context)
                yield page
                
                # Call on_test_end INSIDE the context before closing browser
                try:
                    result = {"success": test_context.success}
                    if not test_context.success and test_context.failure_reason:
                        result["failureDescription"] = test_context.failure_reason
                    reporter.on_test_end(page, test_context, result)
                except Exception as e:
                    if page:
                        reporter.on_error(page, e)
                    raise
            finally:
                # Close browser while event loop is still active
                if page:
                    page.close()
                if browser:
                    browser.close()
    except Exception as e:
        test_context.success = False
        raise


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item):
    """Update test context with pass/fail status and failure reason."""
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and hasattr(item, 'funcargs') and ('rpage' in item.funcargs or 'ios_page' in item.funcargs):
        page = item.funcargs.get('rpage') or item.funcargs['ios_page']
        if hasattr(page, 'test_context'):
            page.test_context.success = rep.outcome == "passed"
            if rep.outcome == "failed" and rep.longrepr:
                # Extract failure reason from the test report
                page.test_context.failure_reason = str(rep.longrepr)



