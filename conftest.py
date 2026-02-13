from os import environ

import pytest
import os
import urllib.parse
import json
from playwright.sync_api import sync_playwright


# Load capabilities from environment variables or fallback to defaults
def get_capabilities():
    return {
        "browserName": os.environ.get("BROWSER_NAME", "Chrome"),
        "browserVersion": os.environ.get("BROWSER_VERSION", "latest"),
        "platformName": os.environ.get("PLATFORM_NAME", "Windows"),
        "platformVersion": os.environ.get("PLATFORM_VERSION", "11"),
        "securityToken": os.environ.get("sec_token", ""),
        "report.jobName": os.environ.get("JOB_NAME", "job"),
        "report.jobNumber": int(os.environ.get("JOB_NUMBER", "1")),
        "report.jobBranch": os.environ.get("JOB_BRANCH", "1.1")
    }

def get_wss_ep():
    cloud = "demo" #os.environ.get('cloud')
    if not cloud:
        raise EnvironmentError("Missing 'cloud' environment variable.")
    capabilities = get_capabilities()
    if not capabilities["securityToken"]:
        raise EnvironmentError("Missing 'sec_token' environment variable.")
    wss_url = f"wss://{cloud}.perfectomobile.com/websocket?{urllib.parse.quote(json.dumps(capabilities, separators=(',', ':')))}"
    return wss_url

@pytest.fixture
def rpage(request):
    """
    Pytest fixture to provide a Playwright page connected to Perfecto cloud.
    Handles browser setup and teardown, with error handling for environment variables.
    """
    wss_ep = get_wss_ep()
    browser = None
    try:
        with sync_playwright() as p:
            browser = p.chromium.connect(wss_ep)
            page = browser.new_page()
            page.set_default_timeout(100000)
            yield page
            browser.close()
    except EnvironmentError as e:  
        pytest.fail(str(e))
    # finally:
    #     if browser:
    #         browser.close()



