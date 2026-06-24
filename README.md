# OrangeHRM UI Automation Testing

基于 **Python + Selenium + Pytest + Page Object Model (POM)** 实现的 OrangeHRM Web 自动化测试项目。

本项目以 OrangeHRM 开源系统为测试对象，模拟真实软件测试项目开发流程，完成了登录、员工管理、退出登录等核心功能的自动化测试，并集成 **HTML 测试报告、失败自动截图、日志记录、测试数据管理** 等功能。

---

# ✨ Features

* ✅ Selenium WebDriver 自动化测试
* ✅ Pytest 测试框架
* ✅ Page Object Model（POM）设计模式
* ✅ BasePage 二次封装
* ✅ Browser Driver 封装
* ✅ YAML 配置与测试数据管理
* ✅ Employee 测试数据自动生成
* ✅ HTML 测试报告（pytest-html）
* ✅ 测试失败自动截图
* ✅ Logging 日志记录
* ✅ Employee Management 完整业务流自动化测试

---

# 🛠 Tech Stack

| Technology  | Description              |
| ----------- | ------------------------ |
| Python      | 自动化测试开发语言                |
| Selenium    | Web UI 自动化测试             |
| Pytest      | 测试框架                     |
| POM         | Page Object Model 页面对象模式 |
| YAML        | 配置与测试数据管理                |
| pytest-html | HTML 测试报告                |
| logging     | 日志记录                     |
| Git         | 版本管理                     |

---

# 📂 Project Structure

```text
orangehrm_auto_test
│
├── common/             # 浏览器、BasePage、Logger、截图、配置读取
├── config/             # YAML 配置、Logging 配置
├── data/               # 测试数据
├── logs/               # 日志文件
├── pages/              # POM 页面对象
├── report/             # HTML 测试报告
├── screenshots/        # 失败自动截图
├── testcase/           # Pytest 测试用例
│   ├── login/
│   └── pim/
├── utils/              # 通用工具类
├── pytest.ini
├── requirements.txt
├── run.py
└── README.md
```

---

# ✅ Test Scenarios

## Login Module

* Login Success
* Wrong Password
* Empty Username
* Empty Password

---

## Dashboard Module

* Logout

---

## PIM Module

* Add Employee
* Search Employee
* Delete Employee

---

## Employee Business Flow

完整业务流程自动化测试：

```text
Login
    ↓
Enter PIM
    ↓
Add Employee
    ↓
Search Employee
    ↓
Verify Search Result
    ↓
Delete Employee
    ↓
Verify Employee Deleted
    ↓
Logout
```

---

# 📊 Test Report

项目集成 **pytest-html** 自动生成 HTML 测试报告。

执行：

```bash
pytest
```

自动生成：

```text
report/report.html
```

测试报告包含：

* 测试通过率
* 测试执行时间
* 测试结果统计
* 失败详细信息

---

# 📸 Failure Screenshot

当测试执行失败时，框架会自动：

```text
Test Failed
      ↓
Capture Screenshot
      ↓
Save to screenshots/
```

截图文件按照：

```text
TestName_YYYYMMDD_HHMMSS.png
```

命名，方便定位问题。

---

# 📝 Logging

项目使用 Python logging 模块记录测试执行过程。

日志内容包括：

* Login Success
* Enter PIM
* Add Employee
* Search Employee
* Delete Employee
* Logout

日志文件输出到：

```text
logs/orangehrm.log
```

---

# 🚀 Quick Start

安装依赖：

```bash
pip install -r requirements.txt
```

运行全部测试：

```bash
pytest
```

运行完成后自动生成：

* HTML Test Report
* Log File
* Failure Screenshot（仅失败时生成）

---

# 📌 Future Plan

计划持续完善以下功能：

* Admin Module Automation
* Leave Module Automation
* Allure Test Report
* Jenkins Continuous Integration
* GitHub Actions CI/CD

---

# 👨‍💻 Author

Information Security Undergraduate

Learning Direction:

* Software Testing
* UI Automation Testing
* Selenium
* Python
* Pytest
