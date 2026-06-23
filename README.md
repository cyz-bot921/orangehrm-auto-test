# OrangeHRM UI 自动化测试

基于 Python、pytest、Selenium 和 Page Object Model 的 OrangeHRM UI 自动化测试框架。

## 安装与运行

```powershell
python -m pip install -r requirements.txt
python run.py
```

环境配置位于 `config/config.yaml`，测试报告、日志和失败截图分别输出到
`report/`、`logs/` 和 `screenshots/`。

## 目录职责

- `common/`：浏览器、页面基类、日志、截图和配置读取封装
- `pages/`：Page Object
- `testcase/`：按业务模块组织的 pytest 用例
- `data/`：YAML 测试数据
- `utils/`：无业务状态的通用工具
