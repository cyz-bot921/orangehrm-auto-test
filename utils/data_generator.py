from datetime import datetime


def generate_employee_data():
    """
    生成唯一员工测试数据
    """

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")

    employee_data = {
        "first_name": "Test",
        "last_name": f"User_{timestamp}",
        "full_name": f"Test User_{timestamp}",
        "employee_id": timestamp[-8:]
    }

    return employee_data