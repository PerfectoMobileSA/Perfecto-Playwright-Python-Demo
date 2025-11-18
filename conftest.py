from os import environ

import pytest
import os
import urllib.parse
import json
from playwright.sync_api import sync_playwright
def pytest_addoption(parser):
    parser.addoption("--perfecto_token", action="store", default="default", help="my custom value")




capabilities = {
    "browserName": "Chrome",
    "browserVersion": "latest",
    "platformName": "Windows",
    "platformVersion": "10",
    "securityToken": os.environ['sec_token'],
    "report.jobName": "job",
    "report.jobNumber": "1",
    "report.jobBranch": "1.1"
}

# Generate websocket endpoint URL (replace {cloud} with your actual cloud name)
wss_ep = f"wss://"+os.environ['cloud']+f".perfectomobile.com/websocket?{urllib.parse.quote(json.dumps(capabilities))}"

@pytest.fixture
def rpage(request):
    with sync_playwright() as p:
        browser = p.chromium.connect(wss_ep)
        page = browser.new_page()
        page.set_default_timeout(10000)  # time in milliseconds, e.g., 10 seconds
        yield page  # yields the actual Page object, not async generator
        browser.close()



