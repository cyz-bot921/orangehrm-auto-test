from selenium.webdriver.common.by import By

from common.base_page import BasePage


class DashboardPage(BasePage):
    page_title = (By.CSS_SELECTOR, "h6.oxd-text--h6")

    def is_loaded(self):
        return "dashboard" in self.driver.current_url.lower()

