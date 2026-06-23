import yaml
from pathlib import Path


def read_yaml(file_path):
    """
    读取 yaml 配置文件
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"配置文件不存在：{file_path}")

    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)