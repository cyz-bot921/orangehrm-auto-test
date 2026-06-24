import time

from pages.pim_page import PimPage
from common.login_util import login


def test_search_employee(driver, employee_data):

    # 公共登录
    login(driver)

    # 进入PIM页面
    pim = PimPage(driver)
    pim.enter_pim()

    # 输入员工姓名，观察是否出现下拉提示
    pim.input_employee_name(employee_data["full_name"])

    # 暂停5秒，观察页面是否出现员工提示列表
    time.sleep(5)