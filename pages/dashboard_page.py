from selenium.webdriver.common.by import By

from common.base_page import BasePage


class DashboardPage(BasePage):

    # 右上角用户下拉菜单
    user_dropdown = (
        By.CSS_SELECTOR,
        ".oxd-userdropdown-tab"
    )

    # Logout按钮
    logout_button = (
        By.XPATH,
        "//a[text()='Logout']"
    )

    # 登录页用户名输入框，用于判断是否退出成功
    username_input = (
        By.NAME,
        "username"
    )

    def click_user_dropdown(self):
        """点击右上角用户菜单"""
        self.click(self.user_dropdown)

    def click_logout_button(self):
        """点击Logout"""
        self.click(self.logout_button)

    def logout(self):
        """退出登录"""
        self.click_user_dropdown()
        self.click_logout_button()

    def logout_success(self):
        """判断是否退出成功"""
        return self.is_element_exist(self.username_input)