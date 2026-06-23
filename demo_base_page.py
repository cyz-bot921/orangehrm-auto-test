from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from common.browser import get_driver
from common.base_page import BasePage
from common.read_yaml import read_yaml


config = read_yaml("config/config.yaml")

driver = get_driver()
page = BasePage(driver)

page.open_url(config["base_url"])

page.input_text((By.NAME, "username"), config["login"]["username"])
page.input_text((By.NAME, "password"), config["login"]["password"])
page.click((By.CSS_SELECTOR, "button[type='submit']"))

WebDriverWait(driver, 60).until(
    lambda d: "dashboard" in d.current_url.lower()
)

print("登录成功，当前地址：", page.get_current_url())

driver.quit()