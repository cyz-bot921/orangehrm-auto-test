from selenium.webdriver.support.ui import WebDriverWait
from pages.login_page import LoginPage
from common.read_yaml import read_yaml


config = read_yaml("config/config.yaml")
BASE_URL = config["base_url"]


def test_login_success(driver):
    login_page = LoginPage(driver)
    login_page.open_url(BASE_URL)

    login_page.login("Admin", "admin123")

    WebDriverWait(driver, 60).until(
        lambda d: "dashboard" in d.current_url.lower()
    )

    assert "dashboard" in driver.current_url.lower()


def test_login_wrong_password(driver):
    login_page = LoginPage(driver)
    login_page.open_url(BASE_URL)

    login_page.login("Admin", "wrong123")

    assert "Invalid credentials" in login_page.get_error_msg()


def test_login_empty_username(driver):
    login_page = LoginPage(driver)
    login_page.open_url(BASE_URL)

    login_page.login("", "admin123")

    assert "Required" in login_page.get_required_msg()


def test_login_empty_password(driver):
    login_page = LoginPage(driver)
    login_page.open_url(BASE_URL)

    login_page.login("Admin", "")

    assert "Required" in login_page.get_required_msg()