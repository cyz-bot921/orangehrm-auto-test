from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from common.base_page import BasePage
from pages.add_employee_page import AddEmployeePage


class PimPage(BasePage):

    pim_menu = (By.XPATH, "//span[text()='PIM']")
    add_button = (By.XPATH, "//button[normalize-space()='Add']")

    employee_name_input = (
        By.XPATH,
        "(//input[@placeholder='Type for hints...'])[1]"
    )

    employee_name_option = (
        By.XPATH,
        "//div[@role='option']"
    )

    search_button = (
        By.XPATH,
        "//button[normalize-space()='Search']"
    )

    first_result_row = (
        By.XPATH,
        "(//div[@class='oxd-table-card'])[1]"
    )

    first_row_delete_button = (
        By.CSS_SELECTOR,
        ".oxd-table-card .bi-trash"
    )

    confirm_delete_button = (
        By.CSS_SELECTOR,
        ".oxd-button--label-danger"
    )

    def enter_pim(self):
        self.click(self.pim_menu)

    def click_add_button(self):
        self.click(self.add_button)
        return AddEmployeePage(self.driver)

    def input_employee_name(self, employee_name):
        self.input_text(self.employee_name_input, employee_name)

    def select_employee_name_option(self):
        WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable(self.employee_name_option)
        ).click()

    def click_search_button(self):
        self.click(self.search_button)

    def search_employee(self, employee_name):
        self.input_employee_name(employee_name)
        self.select_employee_name_option()
        self.click_search_button()

    def get_first_result_text(self):
        return WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located(self.first_result_row)
        ).text

    def wait_employee_in_result(self, first_name, last_name):
        """等待搜索结果刷新，并出现目标员工"""
        WebDriverWait(self.driver, 30).until(
            lambda d: first_name in self.get_first_result_text()
                      and last_name in self.get_first_result_text()
        )

        return self.get_first_result_text()
    def click_first_row_delete_button(self):
        self.click(self.first_row_delete_button)

    def click_confirm_delete_button(self):
        self.click(self.confirm_delete_button)

    def delete_first_employee(self):
        self.click_first_row_delete_button()
        self.click_confirm_delete_button()

    def clear_employee_name(self):
        """清空Employee Name输入框"""
        self.input_text(self.employee_name_input, "")

    def is_no_records_found(self):
        """判断是否显示No Records Found"""
        no_records = (
            By.XPATH,
            "//span[text()='No Records Found']"
        )

        return WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located(no_records)
        )