from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from common.base_page import BasePage


class AddEmployeePage(BasePage):

    # First Name输入框
    first_name_input = (By.NAME, "firstName")

    # Last Name输入框
    last_name_input = (By.NAME, "lastName")

    # Employee Id输入框
    employee_id_input = (
        By.XPATH,
        "//label[text()='Employee Id']/../following-sibling::div//input"
    )

    # Save按钮
    save_button = (By.CSS_SELECTOR, "button[type='submit']")

    # 页面加载遮罩
    form_loader = (By.CSS_SELECTOR, ".oxd-form-loader")

    # 保存成功后进入Personal Details页面
    personal_detail = (
        By.XPATH,
        "//h6[text()='Personal Details']"
    )

    def input_first_name(self, first_name):
        self.input_text(self.first_name_input, first_name)

    def input_last_name(self, last_name):
        self.input_text(self.last_name_input, last_name)

    def input_employee_id(self, employee_id):
        """输入Employee Id"""
        element = WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located(self.employee_id_input)
        )
        element.click()
        element.send_keys("\ue009" + "a")
        element.send_keys(employee_id)

    def wait_form_loader_disappear(self):
        WebDriverWait(self.driver, 30).until(
            EC.invisibility_of_element_located(self.form_loader)
        )

    def click_save_button(self):
        self.wait_form_loader_disappear()
        self.click(self.save_button)

    def add_employee(self, first_name, last_name, employee_id):
        self.input_first_name(first_name)
        self.input_last_name(last_name)
        self.input_employee_id(employee_id)
        self.click_save_button()

    def add_success(self):
        return WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located(self.personal_detail)
        )