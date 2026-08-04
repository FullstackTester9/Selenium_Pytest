from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from base.base_driver import BaseDriver


class ClickCheckbox(BaseDriver):

    SINGLE_CHECKBOX = (By.ID, "checkBox1")   # tuple locator - matches TitlePage's convention
    DEFAULT_WAIT = 10

    def __init__(self, driver):
        super().__init__(driver)

    # ---- Waits ----
    def wait_for_page_to_load(self, timeout: int = DEFAULT_WAIT):
        """Blocks until the browser reports a non-empty page title."""
        self.logger.info("Waiting for the page title to become available")
        WebDriverWait(self.driver, timeout).until(lambda d: d.title != "")
        self.logger.info("Checkbox page is available")

    # ---- Reads ----
    def find_checkbox(self):
        return self.driver.find_element(*self.SINGLE_CHECKBOX)

    def is_checkbox_selected(self) -> bool:
        selected = self.find_checkbox().is_selected()
        self.logger.debug(f"Checkbox selected state: {selected}")
        return selected

    # ---- Actions ----
    def click_checkbox(self) -> None:
        self.logger.info("Clicking checkbox")
        self.find_checkbox().click()

