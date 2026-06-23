import logging
import logging.config
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)


def get_logger(name=__name__):
    config_file = PROJECT_ROOT / "config" / "logging.conf"
    logging.config.fileConfig(config_file, disable_existing_loggers=False)
    return logging.getLogger(name)

