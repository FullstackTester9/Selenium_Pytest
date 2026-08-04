"""
The framework's single worked example: retrieving a web page's title.

Uses the `title_page` fixture (a pages.title_page.TitlePage instance) -
no Selenium locators, waits, or driver calls appear in this file, per
the Page Object Model. The target URL is not referenced here either -
it is defined once in conftest.py (APP_URL) and navigated to before
the page object is handed to the test.
"""

import allure
import pytest

from utils.logger import get_logger

logger = get_logger(__name__)

EXPECTED_TITLE = "Web Testing Page"


class TestPageTitle:
    """Tests for reading the browser's page title."""

    @allure.feature("Page Title")
    @allure.title("The page title matches the expected value")
    @pytest.mark.smoke
    def test_get_page_title(self, title_page):
        logger.info("START test_get_page_title")

        with allure.step("Read the page title"):
            title = title_page.get_title()

        with allure.step("Verify the title matches the expected value"):
            assert title == EXPECTED_TITLE

        logger.info("END test_get_page_title - PASSED")
