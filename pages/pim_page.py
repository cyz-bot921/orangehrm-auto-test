from selenium.webdriver.common.by import By

from common.base_page import BasePage


class PimPage(BasePage):
    add_button = (By.XPATH, "//button[normalize-space()='Add']")
    first_name_input = (By.NAME, "firstName")
    last_name_input = (By.NAME, "lastName")
    save_button = (By.CSS_SELECTOR, "button[type='submit']")

    def add_employee(self, first_name, last_name):
        self.click(self.add_button)
        self.input_text(self.first_name_input, first_name)
        self.input_text(self.last_name_input, last_name)
        self.click(self.save_button)

