import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from playwright.sync_api import Page
from pages.main_page import MainPage


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1920, "height": 1080},
        "ignore_https_errors": True,
    }


@pytest.fixture(autouse=True)
def setup_page(page: Page):
    page.set_default_timeout(30000)
    page.set_default_navigation_timeout(30000)
    yield


@pytest.fixture
def main_page(page: Page) -> MainPage:
    return MainPage(page)
