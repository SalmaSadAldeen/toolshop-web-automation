import os
import pytest

from config.settings import BROWSER, HEADLESS
from core.driver_factory import create_driver
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=BROWSER,
        help="Browser to run tests on: chrome or firefox",
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=HEADLESS,
        help="Run browser in headless mode",
    )


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    web_driver = create_driver(browser=browser, headless=headless)
    yield web_driver
    web_driver.quit()


@pytest.fixture
def login_page(driver):
    return LoginPage(driver)


@pytest.fixture
def inventory_page(driver):
    return InventoryPage(driver)


@pytest.fixture
def logged_in_driver(driver):
    page = LoginPage(driver)
    page.open()
    email = os.getenv("TEST_USER_EMAIL", "customer@practicesoftwaretesting.com")
    password = os.getenv("TEST_USER_PASSWORD", "welcome01")
    page.login(email, password)
    return driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        web_driver = item.funcargs.get("driver") or item.funcargs.get("logged_in_driver")
        if web_driver:
            screenshots_dir = os.path.join("reports", "screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)
            file_name = f"{item.name}.png"
            file_path = os.path.join(screenshots_dir, file_name)
            web_driver.save_screenshot(file_path)

            pytest_html = item.config.pluginmanager.getplugin("html")
            if pytest_html:
                extra = getattr(report, "extra", [])
                extra.append(pytest_html.extras.image(file_path))
                report.extra = extra
