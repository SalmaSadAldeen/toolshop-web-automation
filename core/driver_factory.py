import os
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def create_driver(browser: str = "chrome", headless: bool = False):
    browser = (browser or "chrome").lower()

    if browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        driver_path = os.getenv("GECKO_DRIVER_PATH")
        service = (
            FirefoxService(executable_path=driver_path)
            if driver_path
            else FirefoxService()
        )
        driver = webdriver.Firefox(service=service, options=options)
    else:
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        driver_path = os.getenv("CHROME_DRIVER_PATH")
        if not driver_path:
            local_driver = PROJECT_ROOT / "drivers" / "chromedriver.exe"
            if local_driver.exists():
                driver_path = str(local_driver)
        service = (
            ChromeService(executable_path=driver_path)
            if driver_path
            else ChromeService()
        )
        driver = webdriver.Chrome(service=service, options=options)

    driver.set_page_load_timeout(25)
    driver.implicitly_wait(0)
    return driver
