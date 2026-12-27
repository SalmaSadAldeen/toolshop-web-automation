from selenium.webdriver.common.by import By

from core.base_page import BasePage


class ProductDetailPage(BasePage):
    PRODUCT_NAME = (By.CSS_SELECTOR, "[data-test='product-name']")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "[data-test='unit-price']")
    QUANTITY_INPUT = (By.CSS_SELECTOR, "[data-test='quantity']")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "[data-test='add-to-cart']")
    CART_TOAST = (By.CSS_SELECTOR, ".toast-message, [role='alert']")

    def get_product_name(self) -> str:
        return self.get_text(self.PRODUCT_NAME).strip()

    def get_product_price(self) -> str:
        return self.get_text(self.PRODUCT_PRICE).strip()

    def set_quantity(self, quantity: int) -> None:
        element = self.wait_for_visible(self.QUANTITY_INPUT)
        element.clear()
        element.send_keys(str(quantity))

    def add_to_cart(self) -> None:
        self.click(self.ADD_TO_CART_BUTTON)

    def get_toast_message(self) -> str:
        return self.get_text(self.CART_TOAST).strip()
