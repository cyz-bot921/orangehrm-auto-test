import time
from common.browser import get_driver
from common.read_yaml import read_yaml

config = read_yaml("config/config.yaml")

driver = get_driver()
driver.get(config["base_url"])

time.sleep(5)

driver.quit()