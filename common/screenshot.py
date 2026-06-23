from datetime import datetime
from pathlib import Path


SCREENSHOT_DIR = Path(__file__).resolve().parents[1] / "screenshots"


def take_screenshot(driver, name="screenshot"):
    SCREENSHOT_DIR.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    path = SCREENSHOT_DIR / f"{name}_{timestamp}.png"
    driver.save_screenshot(str(path))
    return path

