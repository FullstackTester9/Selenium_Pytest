from base.base_driver import BaseDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait


class CheckboxGroup(BaseDriver):
    FIRST_CHECKBOX = (By.ID, "checkBox2")
    SECOND_CHECKBOX = (By.ID, "checkBox3")
    THIRD_CHECKBOX = (By.ID, "checkBox4")
    DEFAULT_WAIT = 10

    def __init__(self, driver):
        super().__init__(driver)

    # ---- Waits -----
    def wait_for_page_to_load(self, timeout: int = DEFAULT_WAIT):
        """Blocks until the browser reports a non-empty page title."""
        self.logger.info("Waiting for the page title to become available")
        WebDriverWait(self.driver, timeout).until(lambda d: d.title != "")
        self.logger.info("Checkbox page is available")

    # ---- Reads ----
    def find_first_checkbox(self):
        return self.driver.find_element(*self.FIRST_CHECKBOX)


    def is_first_checkbox_selected(self) -> bool:
        selected = self.find_first_checkbox().is_selected()
        self.logger.debug(f"First checkbox is selected: {selected}")
        return selected


    def find_second_checkbox(self):
        return self.driver.find_element(*self.SECOND_CHECKBOX)


    def is_second_checkbox_selected(self) -> bool:
        selected = self.find_second_checkbox().is_selected()
        self.logger.debug(f"Second checkbox is selected: {selected}")
        return selected


    def find_third_checkbox(self):
        return self.driver.find_element(*self.THIRD_CHECKBOX)

    def is_third_checkbox_selected(self) -> bool:
        selected = self.find_third_checkbox().is_selected()
        self.logger.debug(f"Third checkbox is selected: {selected}")
        return selected


    # ---- Action ----
    def click_first_checkbox(self):
        self.logger.info("Clicking first checkbox")
        self.find_first_checkbox().click()

    def click_second_checkbox(self):
        self.logger.info("Clicking second checkbox")
        self.find_second_checkbox().click()

    def click_third_checkbox(self):
        self.logger.info("Clicking third checkbox")
        self.find_third_checkbox().click()

