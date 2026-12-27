from selenium.webdriver.common.by import By

from core.base_page import BasePage


class CheckoutPage(BasePage):
    PROCEED_STEP_BUTTON = (
        By.CSS_SELECTOR,
        "[data-test='proceed-2'], [data-test='proceed-3']",
    )
    STREET_INPUT = (By.CSS_SELECTOR, "[data-test='street']")
    CITY_INPUT = (By.CSS_SELECTOR, "[data-test='city']")
    STATE_INPUT = (By.CSS_SELECTOR, "[data-test='state']")
    COUNTRY_INPUT = (By.CSS_SELECTOR, "[data-test='country']")
    POSTAL_CODE_INPUT = (By.CSS_SELECTOR, "[data-test='postal_code']")
    PAYMENT_METHOD_SELECT = (By.CSS_SELECTOR, "[data-test='payment-method']")
    FINISH_BUTTON = (By.CSS_SELECTOR, "[data-test='finish']")
    CONFIRMATION_MESSAGE = (
        By.CSS_SELECTOR,
        "[data-test='payment-success-message'], .alert-success",
    )

    def proceed_to_next_step(self) -> None:
        self.click(self.PROCEED_STEP_BUTTON)

    def fill_shipping_address(
        self,
        street: str,
        city: str,
        state: str,
        country: str,
        postal_code: str,
    ) -> None:
        self.type_text(self.STREET_INPUT, street)
        self.type_text(self.CITY_INPUT, city)
        self.type_text(self.STATE_INPUT, state)
        self.type_text(self.COUNTRY_INPUT, country)
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)

    def select_payment_method(self, value: str) -> None:
        element = self.wait_for_visible(self.PAYMENT_METHOD_SELECT)
        element.send_keys(value)

    def finish_order(self) -> None:
        self.click(self.FINISH_BUTTON)

    def get_confirmation_message(self) -> str:
        return self.get_text(self.CONFIRMATION_MESSAGE).strip()
