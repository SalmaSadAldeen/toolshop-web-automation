from selenium.webdriver.common.by import By

from config.settings import BASE_URL
from core.base_page import BasePage


class LoginPage(BasePage):
    URL = f"{BASE_URL}/auth/login"

    EMAIL_INPUT = (By.CSS_SELECTOR, "[data-test='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "[data-test='password']")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "[data-test='login-submit']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='login-error']")

    def open(self):
        self.log.info("Open login page: %s", self.URL)
        self.driver.get(self.URL)
        return self

    def login(self, email: str, password: str):
        self.type(self.EMAIL_INPUT, email)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)
