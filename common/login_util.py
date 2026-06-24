from selenium.webdriver.support.ui import WebDriverWait

from pages.login_page import LoginPage
from common.read_yaml import read_yaml


config = read_yaml("config/config.yaml")


def login(driver):
    """公共登录方法"""

    login_page = LoginPage(driver)

    login_page.open_url(config["base_url"])

    login_page.login(
        config["login"]["username"],
        config["login"]["password"]
    )

    WebDriverWait(driver, 30).until(
        lambda d: "dashboard" in d.current_url.lower()
    )