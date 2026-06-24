from common.login_util import login
from pages.dashboard_page import DashboardPage


def test_logout(driver):

    # 登录
    login(driver)

    # Dashboard页面
    dashboard = DashboardPage(driver)

    # 退出登录
    dashboard.logout()

    # 断言退出成功
    assert dashboard.logout_success()