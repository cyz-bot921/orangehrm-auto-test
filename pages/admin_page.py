from selenium.webdriver.common.by import By

from common.base_page import BasePage


class AdminPage(BasePage):
    page_title = (By.CSS_SELECTOR, "h6.oxd-text--h6")

    def is_loaded(self):
        return "admin" in self.driver.current_url.lower()

