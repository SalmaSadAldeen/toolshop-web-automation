from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from core.base_page import BasePage


class InventoryPage(BasePage):
    PRODUCT_CARDS = (By.CSS_SELECTOR, "[data-test='product-name'], .card-title")
    SEARCH_INPUT = (By.CSS_SELECTOR, "[data-test='search-query']")
    SEARCH_SUBMIT = (By.CSS_SELECTOR, "[data-test='search-submit']")
    SORT_SELECT = (By.CSS_SELECTOR, "[data-test='sort']")
    CART_COUNT = (By.CSS_SELECTOR, "[data-test='cart-quantity']")

    def get_product_names(self) -> list[str]:
        self.wait.until(EC.visibility_of_all_elements_located(self.PRODUCT_CARDS))
        self.wait.until(
            lambda d: any(
                el.text.strip() for el in d.find_elements(*self.PRODUCT_CARDS)
            )
        )
        elements = self.driver.find_elements(*self.PRODUCT_CARDS)
        return [el.text.strip() for el in elements if el.text.strip()]

    def search_product(self, name: str):
        self.type(self.SEARCH_INPUT, name)
        self.click(self.SEARCH_SUBMIT)

    def get_cart_count(self) -> str:
        if not self.is_visible(self.CART_COUNT, timeout=3):
            return "0"
        return self.get_text(self.CART_COUNT).strip()

    def open_first_product(self) -> None:
        element = self.wait.until(EC.element_to_be_clickable(self.PRODUCT_CARDS))
        element.click()
