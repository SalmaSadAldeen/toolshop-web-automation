from selenium.webdriver.common.by import By

from core.base_page import BasePage


class CartPage(BasePage):
    ITEM_ROWS = (By.CSS_SELECTOR, "tbody tr, [data-test='cart-item']")
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='product-title'], td:first-child")
    QUANTITY_INPUTS = (
        By.CSS_SELECTOR,
        "[data-test='product-quantity'], input[type='number']",
    )
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "[data-test='remove-item'], .btn-danger")
    TOTAL_PRICE = (By.CSS_SELECTOR, "[data-test='cart-total']")
    PROCEED_BUTTON = (
        By.CSS_SELECTOR,
        "[data-test='proceed-1'], [data-test='proceed-to-checkout']",
    )

    def get_item_count(self) -> int:
        elements = self.driver.find_elements(*self.ITEM_ROWS)
        return len(elements)

    def get_item_names(self) -> list[str]:
        elements = self.driver.find_elements(*self.ITEM_NAMES)
        return [el.text.strip() for el in elements if el.text.strip()]

    def update_quantity(self, index: int, quantity: int) -> None:
        inputs = self.wait_for_all_visible(self.QUANTITY_INPUTS)
        target = inputs[index]
        target.clear()
        target.send_keys(str(quantity))

    def remove_item(self, index: int = 0) -> None:
        buttons = self.wait_for_all_visible(self.REMOVE_BUTTONS)
        buttons[index].click()

    def get_total_price(self) -> str:
        return self.get_text(self.TOTAL_PRICE).strip()

    def proceed_to_checkout(self) -> None:
        self.click(self.PROCEED_BUTTON)
