from pages.pim_page import PimPage
from common.login_util import login


def test_add_employee(driver, employee_data):

    # 公共登录
    login(driver)

    # 进入PIM页面
    pim = PimPage(driver)
    pim.enter_pim()

    # 点击Add按钮，进入Add Employee页面
    add_employee_page = pim.click_add_button()

    # 新增员工
    add_employee_page.add_employee(
        employee_data["first_name"],
        employee_data["last_name"],
        employee_data["employee_id"]
    )

    # 断言新增成功
    assert add_employee_page.add_success()