import allure

from pages.checkbox.click_checkbox import ClickCheckbox
from utils.logger import get_logger

logger = get_logger(__name__)


class TestCheckbox:
    def test_click_checkbox(self, checkbox: ClickCheckbox) -> None:
        logger.info("START test_click_checkbox")

        with allure.step("Verify the checkbox starts unselected"):
            assert checkbox.is_checkbox_selected() is False

        with allure.step("Click the checkbox"):
            checkbox.click_checkbox()

        with allure.step("Verify the checkbox is now selected"):
            assert checkbox.is_checkbox_selected() is True

        logger.info("END test_click_checkbox - PASSED")
