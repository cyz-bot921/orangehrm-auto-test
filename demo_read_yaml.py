from common.read_yaml import read_yaml

config = read_yaml("config/config.yaml")

print(config)
print(config["base_url"])
print(config["login"]["username"])
print(config["login"]["password"])