from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import TIMEOUT
from utils.logger import get_logger


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)
        self.log = get_logger(self.__class__.__name__)

    def _retry_on_stale(self, action, retries: int = 2):
        for attempt in range(retries + 1):
            try:
                return action()
            except StaleElementReferenceException:
                self.log.warning(
                    "Stale element encountered, retrying (%s/%s)",
                    attempt + 1,
                    retries,
                )
                if attempt == retries:
                    raise

    def find(self, locator):
        def _locate():
            return self.wait.until(EC.visibility_of_element_located(locator))

        return self._retry_on_stale(_locate)

    def click(self, locator):
        def _click():
            element = self.wait.until(EC.element_to_be_clickable(locator))
            self.log.info("Click %s", locator)
            element.click()

        self._retry_on_stale(_click)

    def type(self, locator, text: str):
        def _type():
            element = self.wait.until(EC.visibility_of_element_located(locator))
            element.clear()
            self.log.info("Type into %s", locator)
            element.send_keys(text)

        self._retry_on_stale(_type)

    def get_text(self, locator) -> str:
        def _text():
            element = self.wait.until(EC.visibility_of_element_located(locator))
            return element.text

        return self._retry_on_stale(_text)

    def is_visible(self, locator, timeout: int = 3) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except Exception:
            return False
