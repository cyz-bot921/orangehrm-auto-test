from pages.pim_page import PimPage
from common.login_util import login
from common.logger import get_logger


logger = get_logger(__name__)


def test_employee_flow(driver, employee_data):

    logger.info("===== Start Employee Management Flow =====")

    # 公共登录
    login(driver)
    logger.info("Login success")

    # 进入PIM页面
    pim = PimPage(driver)
    pim.enter_pim()
    logger.info("Enter PIM page")

    # 点击Add按钮，进入Add Employee页面
    add_employee_page = pim.click_add_button()
    logger.info("Enter Add Employee page")

    # 新增员工
    add_employee_page.add_employee(
        employee_data["first_name"],
        employee_data["last_name"],
        employee_data["employee_id"]
    )
    logger.info(f"Add employee: {employee_data['full_name']}")

    # 断言新增成功
    assert add_employee_page.add_success()
    logger.info("Add employee success")

    # 重新进入PIM员工列表页面
    pim.enter_pim()
    logger.info("Back to Employee List page")

    # 搜索刚刚新增的员工
    pim.search_employee(employee_data["full_name"])
    logger.info(f"Search employee: {employee_data['full_name']}")

    # 等待搜索结果刷新，并出现刚刚新增的员工
    result_text = pim.wait_employee_in_result(
        employee_data["first_name"],
        employee_data["last_name"]
    )

    # 精确断言：搜索结果中包含刚刚新增的员工姓名
    assert employee_data["first_name"] in result_text
    assert employee_data["last_name"] in result_text
    logger.info("Search employee success")

    # 删除搜索结果第一行员工
    pim.delete_first_employee()
    logger.info(f"Delete employee: {employee_data['full_name']}")

    # 再次搜索同一个员工
    pim.search_employee(employee_data["full_name"])

    # 断言删除后没有搜索结果
    assert pim.is_no_records_found()
    logger.info("Delete employee success")

    logger.info("===== End Employee Management Flow =====")