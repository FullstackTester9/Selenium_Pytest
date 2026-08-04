import allure
from utils.logger import get_logger
from pages.checkbox.checkbox_group import CheckboxGroup

logger = get_logger(__name__)

class TestCheckboxGroup:
    def test_checkbox_group(self, checkbox_group: CheckboxGroup):
        logger.info("START test_checkbox_group")

        # ---- First checkbox ----
        with allure.step("Verify first checkbox of the group is unchecked"):
            assert checkbox_group.is_first_checkbox_selected() is False

        with allure.step("Click the first checkbox of the group"):
            checkbox_group.click_first_checkbox()

        with allure.step("Verify the first checkbox of the group is checked"):
            assert checkbox_group.is_first_checkbox_selected() is True

        # ---- Second Checkbox ----
        with allure.step("Verify second checkbox of the group is unchecked"):
            assert checkbox_group.is_second_checkbox_selected() is False

        with allure.step("Click the second checkbox of the group"):
            checkbox_group.click_second_checkbox()

        with allure.step("Verify the second checkbox of the group is checked"):
            assert checkbox_group.is_second_checkbox_selected() is True

        # ---- Third Checkbox ----
        with allure.step("Verify third checkbox of the group is unchecked"):
            assert checkbox_group.is_third_checkbox_selected() is False

        with allure.step("Click the third checkbox of the group"):
            checkbox_group.click_third_checkbox()

        with allure.step("Verify the third checkbox of the group is checked"):
            assert checkbox_group.is_third_checkbox_selected() is True

        logger.info("END test_checkbox_group - PASSED")