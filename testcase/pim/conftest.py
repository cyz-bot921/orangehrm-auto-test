import pytest

from utils.data_generator import generate_employee_data


@pytest.fixture
def employee_data():
    """
    生成员工测试数据
    同一个测试用例中可以复用这份数据
    """
    return generate_employee_data()