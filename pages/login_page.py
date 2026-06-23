from selenium.webdriver.common.by import By
from common.base_page import BasePage


class LoginPage(BasePage):
    username_input = (By.NAME, "username")
    password_input = (By.NAME, "password")
    login_button = (By.CSS_SELECTOR, "button[type='submit']")
    error_msg = (By.CSS_SELECTOR, ".oxd-alert-content-text")
    required_msg = (By.CSS_SELECTOR, ".oxd-input-field-error-message")

    def login(self, username, password):
        self.input_text(self.username_input, username)
        self.input_text(self.password_input, password)
        self.click(self.login_button)

    def get_error_msg(self):
        return self.get_text(self.error_msg)

    def get_required_msg(self):
        return self.get_text(self.required_msg)