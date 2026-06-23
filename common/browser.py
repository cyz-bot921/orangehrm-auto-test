from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from common.read_yaml import read_yaml


def get_driver():
    """
    创建并返回 Chrome 浏览器对象
    """

    # 读取配置文件
    config = read_yaml("config/config.yaml")

    browser_name = config["browser"]["name"]
    implicitly_wait = config["browser"]["implicitly_wait"]
    page_load_timeout = config["browser"]["page_load_timeout"]

    if browser_name.lower() == "chrome":

        # Chrome 启动配置
        options = webdriver.ChromeOptions()

        # 页面加载到 DOM 即继续执行，提高速度
        options.page_load_strategy = "eager"

        # 一些常用启动参数
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-notifications")
        options.add_argument("--start-maximized")

        # 本地 chromedriver 路径（使用已经下载好的驱动）
        service = Service(
            r"C:\Users\chen\.wdm\drivers\chromedriver\win64\149.0.7827.155\chromedriver-win64\chromedriver.exe"
        )

        driver = webdriver.Chrome(
            service=service,
            options=options
        )

    elif browser_name.lower() == "edge":

        driver = webdriver.Edge()

    else:

        raise ValueError(f"暂不支持浏览器：{browser_name}")

    # 浏览器基础配置
    driver.implicitly_wait(implicitly_wait)
    driver.set_page_load_timeout(page_load_timeout)

    return driver