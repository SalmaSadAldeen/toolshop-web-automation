import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService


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
        service = (
            ChromeService(executable_path=driver_path)
            if driver_path
            else ChromeService()
        )
        driver = webdriver.Chrome(service=service, options=options)

    driver.implicitly_wait(0)
    return driver
