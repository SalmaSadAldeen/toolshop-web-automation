from selenium import webdriver
from config.settings import TIMEOUT

BROWSERS = {
    "chrome": (webdriver.Chrome, webdriver.ChromeOptions),
    "firefox": (webdriver.Firefox, webdriver.FirefoxOptions),
    "edge": (webdriver.Edge, webdriver.EdgeOptions),
}


def create_driver(browser: str = "chrome", headless: bool = False):
    browser_name = browser.lower()
    if browser_name not in BROWSERS:
        raise ValueError(f"Unsupported browser: {browser}")

    driver_cls, options_cls = BROWSERS[browser_name]
    options = options_cls()

    if headless:
        if browser_name == "firefox":
            options.add_argument("-headless")
        else:
            options.add_argument("--headless=new")

    if browser_name in ("chrome", "edge"):
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-notifications")

    driver = driver_cls(options=options)
    driver.set_page_load_timeout(TIMEOUT)
    if browser_name == "firefox":
        driver.set_window_size(1920, 1080)
    else:
        driver.maximize_window()

    driver.implicitly_wait(0)
    return driver
