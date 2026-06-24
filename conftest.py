import pytest

from common.browser import get_driver
from common.screenshot import take_screenshot


@pytest.fixture
def driver(request):
    driver = get_driver()

    yield driver

    # 如果测试失败，则自动截图
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        take_screenshot(driver, request.node.name)

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    setattr(item, "rep_" + rep.when, rep)