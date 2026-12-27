from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from config.settings import BASE_URL
from core.base_page import BasePage


class LoginPage(BasePage):
    URL = f"{BASE_URL.rstrip('/')}/auth/login"

    EMAIL_INPUT = (By.CSS_SELECTOR, "[data-test='email'], #email")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "[data-test='password'], #password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "[data-test='login-submit'], #submit")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='login-error'], .alert-danger, [role='alert']")

    def open(self):
        self.log.info("Open login page: %s", self.URL)
        self.driver.get(self.URL)
        self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
        return self

    def login(self, email: str, password: str):
        self.type(self.EMAIL_INPUT, email)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)
