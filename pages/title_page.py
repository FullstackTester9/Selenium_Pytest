"""
Page Object for retrieving a web page's title.

This is the framework's single worked example, kept deliberately small
so it is easy to read end to end: one page object showing how the
Page Object Model, the generic `page` factory fixture, logging, and
Allure reporting all fit together.
"""

from selenium.webdriver.support.ui import WebDriverWait

from base.base_driver import BaseDriver


class TitlePage(BaseDriver):
    """Page Object exposing the browser's page title."""

    DEFAULT_WAIT = 10

    def __init__(self, driver):
        # BaseDriver.__init__ sets self.driver and self.logger
        # (logger name = "TitlePage").
        super().__init__(driver)

    # ---- Waits ----
    def wait_for_page_to_load(self, timeout: int = DEFAULT_WAIT):
        """Blocks until the browser reports a non-empty page title."""
        self.logger.info("Waiting for the page title to become available")
        WebDriverWait(self.driver, timeout).until(lambda d: d.title != "")
        self.logger.info("Page title is available")

    # ---- Reads ----
    def get_title(self) -> str:
        """Return the current page's <title> text."""
        title = self.driver.title
        self.logger.info(f"Page title read: {title!r}")
        return title
